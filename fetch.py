#!/usr/bin/env python3
"""Fetcher harga/stok KlikIndomaret (kanal Xpress) via gateway ap-mc.
Jalan di GitHub Actions (IP bersih). Hasil -> data.json di repo.
Bukan harga toko retail; labeli sebagai Xpress."""
import json, os, time, datetime
from curl_cffi import requests as cr

BASE = "https://ap-mc.klikindomaret.com"
SEARCH = "/assets-klikidmcore/api/get/catalog-xpress/api/webapp/search/result"
cfg = json.load(open("config.json"))
store = cfg["store"]

s = cr.Session(impersonate="chrome124")
s.headers.update({
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/142.0.0.0 Safari/537.36",
    "Accept": "application/json, text/plain, */*",
    "Accept-Language": "id-ID,id;q=0.9",
    "Referer": "https://www.klikindomaret.com/",
    "Origin": "https://www.klikindomaret.com",
})

def cari(keyword):
    r = s.get(BASE + SEARCH, params={
        "keyword": keyword, "storeCode": store["code"],
        "latitude": store["latitude"], "longitude": store["longitude"],
        "mode": store["mode"], "districtId": store["districtId"],
        "page": 0, "size": 10}, timeout=25)
    if r.status_code != 200:
        return {"error": f"HTTP {r.status_code}"}
    data = r.json()
    return (data.get("data") or {}).get("content") or []

hasil = {"diambil": datetime.datetime.now(datetime.timezone.utc).isoformat(),
         "toko": store["code"], "kanal": "xpress", "produk": {}}
gagal = 0
for plu in cfg["watchlist"]:
    try:
        content = cari(plu)
        if isinstance(content, dict):
            hasil["produk"][plu] = content; gagal += 1
        else:
            p = next((x for x in content if str(x.get("plu")) == str(plu)), None)
            hasil["produk"][plu] = ({"error": "not_found"} if not p else {
                "nama": p.get("productName"), "harga": p.get("price"),
                "harga_final": p.get("finalPrice"), "promo": p.get("promoText"),
                "diskon": p.get("discountText"), "selling": p.get("selling"),
                "permalink": p.get("permalink")})
    except Exception as e:
        hasil["produk"][plu] = {"error": str(e)[:200]}; gagal += 1
    time.sleep(cfg.get("jeda_detik", 3))

json.dump(hasil, open("data.json", "w"), indent=1, ensure_ascii=False)
print(json.dumps(hasil, indent=1, ensure_ascii=False))
# exit non-zero bila semua gagal -> GitHub kirim email alarm
print("gagal:", gagal, "dari", len(cfg["watchlist"]))
raise SystemExit(0)
