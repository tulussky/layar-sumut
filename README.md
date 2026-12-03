# Layar Sumut — Peta Bioskop Sumatera Utara

[Proyek 2 · Evaluasi Kualitas Data & Hasil Analisis](https://tulussky.github.io/layar-sumut/proyek-2/) menganalisis data, filter, dan kesimpulan Proyek 1 menurut Materi 13–14. Hasil audit cabang, matriks wilayah, dan lab residual tersedia di halaman evaluasi.

[Proyek 1 · Peta Layar Sumut](https://tulussky.github.io/layar-sumut/). Proyek WebGIS ringan: 19 cabang, 4 jaringan, 7 kabupaten/kota.

## Cara membuka

1. Unduh atau klon repositori, lalu masuk ke direktori yang berisi index.html.
2. Klik dua kali index.html di Chrome. Google Road menjadi tampilan awal; internet diperlukan untuk gambar peta dasar.
3. Sebagai alternatif membuka lewat server lokal, jalankan Buka_Peta_Mac.command atau ketik `python3 jalankan_peta.py` dari folder proyek. Biarkan terminal terbuka.

Daftar, pencarian, dan filter tidak memerlukan koneksi setelah berkas lokal tersedia. Basemap tetap memerlukan internet.

## Fitur

- Filter jaringan: XXI, Cinépolis, CGV, Platinum Cineplex.
- Filter kabupaten/kota dan pencarian nama, mal, atau alamat.
- Kartu daftar dan penanda peta saling terhubung.
- Popup alamat, koordinat, sumber, dan petunjuk arah.
- Ringkasan jumlah cabang menurut jaringan mengikuti filter.
- Unduh CSV hasil filter; data lengkap CSV, JSON, dan GeoJSON disertakan.
- Pilihan peta dasar Google Road ↔ Esri Satelit, bisa diganti kapan saja.
- Centang Batas provinsi dan Batas kabupaten/kota untuk mengaktifkan/menonaktifkan garis wilayah.
- Batas 33 kabupaten/kota Sumatera Utara, dengan nama wilayah saat kursor diarahkan.

## Berkas

index.html: halaman utama; style.css: tampilan; app.js: logika.
data.json: data kanonis; data.js: salinan yang dibaca langsung oleh halaman.
data.geojson: ekspor untuk QGIS/aplikasi SIG.
Daftar_Bioskop_Sumatera_Utara.csv: tabel yang dapat dibuka di Excel.
batas.js: batas provinsi disederhanakan, untuk tampilan.
batas_kabkota.js dan Batas_Kabupaten_Kota_Sumatera_Utara.geojson: batas 33 kabupaten/kota.
SUMBER_DAN_METODE.md: sumber, metode, dan keterbatasan.

Baca sumber dan metode sebelum menggunakan data dalam laporan. Daftar ini bukan jaminan seluruh bioskop tercakup atau semuanya beroperasi pada setiap waktu. Tidak memuat jadwal film atau harga tiket.

## Judul tugas yang disarankan

Pemetaan Persebaran Bioskop di Provinsi Sumatera Utara Berdasarkan Jaringan Bioskop Menggunakan WebGIS.

Unit analisis adalah cabang bioskop. Satu mal/cabang tidak dipecah berdasarkan kelas studio. Tanggal pemeriksaan sumber: 19 November 2026.

## Pilihan peta

Di atas peta, pilih Google Road atau Esri Satelit pada menu Peta dasar. Pilihan ini bisa diganti bolak-balik tanpa mengubah filter jaringan/kota. Centang Batas kabupaten/kota untuk melihat batas wilayah; hilangkan centangnya untuk menyembunyikan. Batas awalnya nonaktif agar peta tetap ringan secara visual.

## Evaluasi kualitas data

Jalankan `python3 audit/audit.py . hasil` dengan GDAL/OGR dan GEOS. Folder audit memuat hasil per cabang serta pemeriksaan overlap. Seluruh 19 label kabupaten/kota sesuai dengan overlay batas dalam proyek. Verifikasi posisi absolut membutuhkan titik kontrol independen.
