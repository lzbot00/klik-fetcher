# Klik Fetcher (uji coba, belum tersambung ke LZBOT)

Ambil harga/stok KlikIndomaret kanal **Xpress** (bukan harga toko retail)
tiap 30 menit di GitHub Actions, hasil ditulis ke `data.json` di repo ini.

## Cara pasang (5 menit, dari HP bisa)
1. Buat repo baru di GitHub, nama bebas (mis. `klik-fetcher`), **Public**
   (Actions gratis tanpa batas menit).
2. Upload semua isi folder ini ke repo — termasuk folder `.github`
   (kalau upload via web GitHub, folder tersembunyi harus dibuat manual:
   Add file > Create new file > nama `.github/workflows/fetch.yml`,
   lalu tempel isinya).
3. Tab **Actions** > workflow `klik-fetcher` > **Run workflow**.
4. Tunggu ±1 menit, buka `data.json` di repo:
   - ada nama + harga produk = **tembus**, jalur ini hidup.
   - `error HTTP 403` = IP GitHub ikut ditolak, jalur ini mati juga.

## Ganti watchlist / toko
Edit `config.json`: `watchlist` = daftar PLU; `store` = kode toko Xpress
+ koordinat + districtId. Jeda antar request jangan di bawah 3 detik.

## Catatan
- Jadwal bawaan tiap 30 menit (cron GitHub best-effort, bisa telat).
  Mau tiap 5 menit persis: pakai cron-job.org memicu workflow_dispatch
  seperti repo StockNotifier.
- Kalau semua produk gagal, workflow merah dan GitHub email alarm.
