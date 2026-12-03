# Hasil pemeriksaan

Tanggal: 19 November 2026.

- Dataset: 19 cabang, 4 jaringan, 7 kabupaten/kota.
- ID, nama cabang, dan pasangan koordinat unik: 19 dari 19.
- Titik di dalam poligon resolusi penuh North Sumatra dari geoBoundaries: 19 dari 19.
- CSV dan GeoJSON masing-masing memuat 19 cabang, berasal dari data kanonis yang sama.
- Sintaks JavaScript diperiksa dengan node --check.
- Uji browser desktop: Cinépolis menghasilkan 5 cabang; Cinépolis + Kota Pematangsiantar menghasilkan 1; semua jaringan + Kota Pematangsiantar menghasilkan 2; CGV menghasilkan 1.
- Pencarian “morawa” menghasilkan Suzuya Tanjung Morawa XXI, Kabupaten Deli Serdang.
- Pencarian tanpa kecocokan menghasilkan 0 dan menonaktifkan tombol unduh CSV.
- Pemilihan kartu membuka detail lokasi; reset mengembalikan 19 hasil; informasi sumber dapat dibuka dan ditutup.
- Tampilan peta dasar dan ikon layer diperiksa di browser desktop.

Pemeriksaan ini bukan survei lapangan atau jaminan status operasional terkini. Ketelitian koordinat mengikuti sumber. Pengujian batas dilakukan pada tingkat provinsi; label kabupaten/kota mengikuti alamat yang diperiksa. Lihat SUMBER_DAN_METODE.md.

## Revisi peta dasar dan batas wilayah

- Google Road → Esri Satelit → Google Road diuji di browser; kedua gambar peta tampil.
- Centang batas kabupaten/kota diaktifkan, dinonaktifkan, kemudian diaktifkan kembali; garis dan legenda mengikuti pilihan.
- Centang batas provinsi dapat dinonaktifkan dan diaktifkan kembali secara terpisah.
- Filter Cinépolis tetap menghasilkan 5 cabang; reset kembali ke 19 cabang dan mempertahankan pilihan batas.
- Dataset batas berisi 33 nama unik: 25 kabupaten dan 8 kota. Fitur danau tidak dihitung sebagai wilayah administrasi.
