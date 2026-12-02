---
name: m5-demo-dan-slide
description: Panduan orang Demo-dan-Slide untuk Milestone 5 IF3141 K02-G02 - menyusun salindia presentasi (isi per slide dan gaya visual), merekam video demo, merekam video presentasi, menggabungkan video, dan mengunggah ke YouTube. Pakai bila kamu pemegang slide dan video.
---

# Demo dan Slide: salindia, video demo, video presentasi

Baca `m5-panduan-umum` dulu (aturan, format, nama berkas). Skill ini hanya untuk bagianmu. Semua langkah bisa dikerjakan manual.

## Bagianmu

| Deliverable | Aturan panduan | Hasil |
|---|---|---|
| Salindia presentasi | Maksimal 10 slide di luar cover dan lampiran, Bahasa Indonesia, *pitch deck* atau *detailed deck*, PDF | `IF3141 - Presentasi Hasil Implementasi Sistem Informasi - K02 - G02.pdf` |
| Video demo | Maksimal 20 menit, *voice over* suara anggota (bukan AI), layar disunting, kolase bila lebih dari satu peran | Berkas video |
| Video presentasi | Maksimal 10 menit, wajah semua anggota dan slide tampil bersamaan, gaya *pitching* | Berkas video |
| Video gabungan | Presentasi plus demo, maksimal 30 menit, 1080p disarankan, YouTube *Unlisted* | Tautan YouTube |

Video presentasi, penggabungan, dan unggah YouTube ikut di sini karena slide milikmu. Kalau tim memutuskan lain, tukar saja asal ada satu penanggung jawab. Semua anggota tetap wajib tampil dan bicara di video presentasi.

## Bahan

- `docs/fitur.md`: fitur F-01 sampai F-14, aturan bisnis, dan layar P-01 sampai P-42 beserta berkas gambar.
- `docs/img/` dan `docs/img/bawaan/`: tangkapan layar siap pakai untuk slide.
- README: deskripsi sistem, alur demo per peran, kredensial, kesimpulan dan saran.
- `docs/perubahan-terhadap-m4.md`: keterbatasan yang jujur (bagian 4).
- Dokumen M1 sampai M4 di Drive tim. Isi slide bagian latar belakang dan rancangan **diambil dari sana**, bukan dari repositori (repositori publik dan TOR memuat perjanjian kerahasiaan, jadi data nyata warung tidak boleh masuk ke repositori).

# Bagian 1. Salindia

## Gaya visual

Tiga deck contoh yang dibagikan Athilla dipilih karena alurnya runtut dan ikonnya konsisten. Ciri yang ditiru (diambil dari strukturnya, bukan untuk disalin isinya):

1. **Judul berupa kalimat pesan**, bukan label. Bentuk `Topik: kesimpulan yang ingin diingat`. Contoh: `Stok manual: selisih baru ketahuan setelah warung tutup`. Pembaca harus paham slide hanya dari judul.
2. **Label bagian kecil di atas judul** dengan huruf kapital (misal `LATAR BELAKANG`, `SOLUSI`, `IMPLEMENTASI`).
3. **Bilah navigasi bagian** di pojok atas yang menampilkan semua bagian dan menyorot bagian yang sedang dibahas, plus **nomor halaman** di sudut. Penonton video selalu tahu posisinya.
4. **Satu pesan per slide**, teks seminimal mungkin, gambar besar. Isi slide boleh dipecah jadi kartu pendek, bukan paragraf.
5. **Angka besar** untuk fakta kunci (tiga angka berdampingan, tiap angka dengan keterangan satu baris).
6. **Kartu bernomor dengan ikon** untuk daftar fitur atau keunggulan: ikon, judul dua sampai tiga kata, satu kalimat penjelasan.
7. **Alur bernomor** dengan panah untuk proses (masukan, proses, keluaran), tiap langkah punya ikon.
8. **Kotak *Key Takeaway*** di bagian bawah slide analisis, satu kalimat kesimpulan.
9. **Diagram arsitektur berlapis** dengan label lapisan di sisi (klien, kontainer, server, basis data).
10. **Peta perjalanan pengguna** (peran, aksi, hasil) untuk demonstrasi alur lintas peran.
11. **Linimasa kuartalan** untuk rencana lanjutan.
12. **Catatan kaki** untuk sumber dan rujukan ke lampiran (`*Detail pada Appendix 2`).
13. **Slide penutup** berisi anggota, peran, dan satu kalimat visi.
14. **Lampiran** berjudul `Appendix N. Judul`, boleh padat dan berupa tabel.

### Ikon

- Satu set ikon saja, gaya garis (*outline*), tebal garis sama, satu warna. Sumber bebas: Material Symbols, Lucide, atau Phosphor. Jangan campur gaya, jangan pakai emoji.
- Satu ikon per butir, ukuran seragam, diletakkan di kiri judul kartu atau di atas kartu.
- Pakai ikon yang artinya langsung: stok (kotak), impor (panah ke dalam), hitung (kalkulator), persetujuan (centang), laporan (grafik), akses (kunci).

### Warna dan huruf

- Warna mengikuti **petunjuk atau templat warna yang dipegang tim**. Panduan asisten tidak memuat palet, hanya menilai "pemilihan warna". Bila belum ada, pakai usulan ini:

| Peran | Warna | Heks |
|---|---|---|
| Utama (judul, bilah) | Biru tua | `#14213D` |
| Aksen (sorotan, ikon) | Oranye hangat | `#F28C28` |
| Latar | Krem | `#FFF6E9` |
| Teks | Abu tua | `#3A3F4B` |
| Peringatan > 2% | Kuning | `#F5C542` |
| Bahaya > 10% | Merah | `#D64545` |
| Berhasil | Hijau | `#2E9E6B` |

- Kuning, merah, dan hijau hanya untuk makna status, sama dengan layar aplikasi (baris kuning selisih > 2%, merah > 10%).
- Maksimal tiga warna utama ditambah netral. Kontras teks dan latar cukup untuk terbaca saat video 1080p.
- Huruf: IBM Plex Sans (sama dengan dokumen, tersedia di Google Slides lewat *More fonts*). Judul 28 sampai 32 pt, isi minimal 16 pt, catatan kaki 10 sampai 12 pt.
- Format 16:9. Margin seragam, grid sama di semua slide, logo atau nama kelompok di posisi yang sama.

## Isi per slide (10 slide, plus cover dan lampiran)

Isi slide mengikuti urutan konten yang diminta panduan. Bagian M1 dan M2 dipadatkan karena batas 10 slide.

| # | Bagian | Contoh judul | Isi dan visual | Sumber |
|---|---|---|---|---|
| Cover | | `Sistem Pengelolaan Stok dan Pelaporan Operasional Terintegrasi Berbasis Odoo untuk Warung Insinyur` | Nama sistem, satu baris tagline, `Kelompok 02 - K02`, lima anggota beserta peran, ITB, IF3141 | |
| 1 | Latar belakang | Warung Insinyur mencatat stok dan penjualan di dua tempat terpisah | Profil dan strategi singkat (warung Indomie, belasan karyawan, tiga lokasi kerja: *Kitchen*, *Bar*, Gudang). Alur kondisi sekarang: *bin card* → POS → rekap manual. Tiga angka besar dari M1 | M1 |
| 2 | Latar belakang | Selisih stok baru ketahuan setelah warung tutup, pemesanan sering terlambat | Lingkungan bisnis (satu ringkasan analisis di M1) lalu tiga masalah prioritas berbentuk kartu berikon, masing-masing dengan akibat. Kotak *Key Takeaway* | M1 |
| 3 | Solusi | Kebutuhan: satu sumber stok, cocokkan otomatis, laporan tanpa susun tangan | Tabel kondisi sekarang vs diharapkan, dihubungkan ke kebutuhan RQ-02, RQ-03, RQ-04 (dan RQ-08) | M2 |
| 4 | Solusi | Odoo dipilih karena skor tertinggi dan paling sesuai anggaran | Perbandingan alternatif dengan skor, sorot yang terpilih, tiga alasan utama berikon | M2 |
| 5 | Solusi | Lima peran, 13 kebutuhan fungsional, dan dua aturan selisih menjadi acuan | Diagram konteks sederhana, kartu lima aktor, aturan selisih > 2% ditandai dan > 10% perlu persetujuan | M3 |
| 6 | Rancangan | Rancangan memetakan 13 kebutuhan ke 13 *use case* | Pilih dua sampai tiga diagram yang paling menjelaskan, misalnya *use case*, DFD level 1, dan *sequence diagram* UC-06. Sisanya ke lampiran | M4 |
| 7 | Implementasi | Satu modul custom di atas Odoo 17 menangani yang tidak ada di bawaan | Diagram berlapis: peramban, Odoo 17 di Docker, PostgreSQL 16. Dua modul: `warung_insinyur` (konfigurasi) dan `warung_operasional` (custom, dari nol). Enam model custom dan 37 tes | repositori |
| 8 | Implementasi | Satu hari penjualan mengalir dari Kasir sampai persetujuan Supervisor | Peta perjalanan empat peran: Kasir impor, sistem hitung pemakaian, Penanggung Jawab Stok hitung, Supervisor setujui. Gambar P-22, P-26, P-15, P-16, P-42 | `docs/img/` |
| 9 | Implementasi | Laporan dan hak akses menjaga data tetap terbaca dan terkendali | Gambar P-27 (laporan selisih), P-36 (penjualan per menu), P-38 (rekap), matriks peran yang menunjukkan Kasir tidak membuka laporan | `docs/img/` |
| 10 | Penutup | Dampak nyata, batasan jujur, dan langkah lanjut | Dampak terhadap masalah di slide 2 (tanpa angka yang belum diukur), empat keterbatasan, linimasa rencana lanjutan, satu kalimat penutup | README, `docs/perubahan-terhadap-m4.md` |

Lampiran (tidak dihitung): pemetaan F-xx ke FR dan UC (Tabel 1.1 dan 1.2), daftar 14 fitur, tabel pengujian 37 tes, ringkasan perubahan terhadap M4, diagram M4 tambahan.

Keterbatasan yang boleh dinyatakan (jangan diklaim terpenuhi): persetujuan hari yang sama tidak dipaksa, 2FA belum dikonfigurasi, tidak ada layar `KejadianStokHabis`, kinerja belum diukur dengan data operasional.

Angka dampak: pakai hanya yang bisa ditelusuri ke M1 sampai M4 atau hasil tes. Jangan menambah angka penghematan atau persentase perbaikan yang belum pernah diukur.

## Alur menyusun

1. Salin angka dan kalimat kunci dari M1 sampai M4 ke satu berkas kerja (jangan ke repositori).
2. Pasang kerangka: ukuran 16:9, warna, huruf, bilah navigasi, nomor halaman.
3. Isi slide 1 sampai 10 satu per satu, tulis judul kalimat pesan dulu.
4. Masukkan gambar dari `docs/img/`, dilengkapi sorotan (kotak, panah). Gambar harus terbaca setelah diekspor ke video 1080p.
5. Periksa: setiap slide bisa dipahami dari judulnya, tidak ada paragraf, teks ≥ 16 pt.
6. Ekspor PDF dan beri nama sesuai tabel.

# Bagian 2. Video demo (maksimal 20 menit)

Syarat panduan: *voice over* suara anggota kelompok, layar disunting secara visual (teks deskriptif, panah, *zoom*), fitur yang melibatkan lebih dari satu peran **harus dikolase** layarnya, tidak hanya mengandalkan *voice over*.

## Persiapan

1. `./scripts/siapkan_database.sh` untuk keadaan bersih (ulangi tiap pengambilan ulang).
2. Siapkan satu peramban atau profil per peran, masing-masing sudah masuk (Kasir, Penanggung Jawab Stok, Supervisor, Head Store, Owner). Akun ada di README bagian Kredensial.
3. Siapkan `custom_addons/warung_operasional/sample/penjualan_2026-11-20.csv` dan `penjualan_2026-11-21_galat.csv`.
4. Rekam 1920×1080, zoom peramban 110 sampai 125% agar teks terbaca. Mikrofon eksternal bila ada, ruang tenang.
5. Tulis naskah per segmen. Satu anggota boleh membaca semua atau bergantian.

## Skenario (total di bawah 20 menit)

| Menit | Fitur | Peran di layar | Kolase |
|---|---|---|---|
| 0:00 | Pembuka, layar masuk, menu per peran (F-13) | Semua | Kasir dan Supervisor berdampingan, menu berbeda |
| 1:30 | Data induk: bahan, *supplier*, takaran (F-01, F-02, F-03) | Supervisor, *Head Store* | Tidak perlu |
| 4:30 | Batas stok, draf pesanan, konfirmasi dan PDF (F-09, F-10) | Supervisor | Tidak perlu |
| 7:00 | Penerimaan barang sebagian (F-05) | Penanggung Jawab Stok, Supervisor | Ya: penerimaan di satu layar, status pesanan di layar Supervisor |
| 8:30 | Impor penjualan, ditolak, pemakaian teoretis (F-06, F-07) | Kasir, Supervisor | Ya: Kasir impor, Supervisor melihat stok bahan berkurang |
| 12:00 | Hitung stok, selisih > 10%, persetujuan (F-04, F-14) | Penanggung Jawab Stok, Supervisor | Ya: penghitung tidak melihat selisih, Supervisor menyetujui |
| 15:30 | Laporan selisih, dasbor, rekap bulanan (F-08, F-11, F-12) | *Head Store*, Owner, Supervisor | Tidak perlu |
| 18:30 | Penutup dan batasan akses (Kasir tidak dapat membuka laporan) | Kasir | Tidak perlu |

Targetkan 17 sampai 18 menit supaya ada ruang bagi penyuntingan.

## Penyuntingan

- Teks judul tiap fitur (`F-06 Impor Penjualan`) dengan gaya huruf dan warna yang sama dengan slide.
- Panah atau lingkaran pada tombol yang ditekan, *zoom* ke pesan galat dan kolom selisih.
- Kolase: dua atau tiga jendela berdampingan dengan label peran di tiap jendela, kedua aksi terlihat bersamaan.
- Transisi sederhana. Hindari efek yang mengalihkan perhatian.
- Pastikan suara jelas. Tidak boleh suara hasil AI.

# Bagian 3. Video presentasi, penggabungan, dan unggah

## Video presentasi (maksimal 10 menit)

- Layar harus menampilkan **wajah semua anggota dan slide yang sedang dibahas bersamaan**. Tata letak: slide besar di kiri sekitar 75%, kolom wajah di kanan atau tepi bawah.
- Gaya *pitching* kepada klien, bukan membaca slide. Bagi giliran bicara per slide supaya semua anggota tampil.
- Anggaran waktu: cover 20 detik, slide 1 sampai 10 masing-masing sekitar 55 detik, total sekitar 9 menit 30 detik.
- Cara merekam: Zoom atau Google Meet dengan semua kamera menyala dan *share screen* slide, lalu rekam. Atau OBS dengan pemandangan slide dan kolom wajah.
- Boleh disunting kreatif (judul bagian, transisi) asal esensi tetap.

## Menggabungkan

Presentasi dahulu, lalu demo. Samakan resolusi dan laju bingkai, lalu gabungkan:

```bash
ffmpeg -i presentasi.mp4 -i demo.mp4 \
  -filter_complex "[0:v]scale=1920:1080,setsar=1,fps=30[v0];[1:v]scale=1920:1080,setsar=1,fps=30[v1];[0:a]aresample=48000[a0];[1:a]aresample=48000[a1];[v0][a0][v1][a1]concat=n=2:v=1:a=1[v][a]" \
  -map "[v]" -map "[a]" -c:v libx264 -crf 18 -preset medium -c:a aac -b:a 192k gabungan.mp4
```

Cek durasi (harus di bawah 30 menit):

```bash
ffprobe -v error -show_entries format=duration -of default=nw=1:nk=1 gabungan.mp4
```

Alat penyuntingan lain (CapCut, DaVinci Resolve, Premiere) boleh dipakai asal ekspor 1080p.

## Mengunggah

1. Unggah ke kanal YouTube perwakilan kelompok, visibilitas **Unlisted**.
2. Judul persis: `IF3141 || Demo Implementasi Hasil Sistem Informasi || Kelompok 02 Kelas 02`.
3. Buka tautan di jendela tanpa akun untuk memastikan bisa diputar.
4. Kirim tautan ke Dokumen-1 (untuk Lampiran) dan kumpulkan lewat formulir tugas besar bersama tautan repositori dan berkas PDF.

# Daftar periksa

- [ ] Slide: maksimal 10 di luar cover dan lampiran, judul kalimat pesan, teks minimal, ikon satu gaya, warna konsisten, PDF dengan nama benar.
- [ ] Isi slide sesuai urutan panduan (profil, kondisi, lingkungan, masalah, kesenjangan, solusi, kebutuhan, gambaran sistem, rancangan, implementasi).
- [ ] Tidak ada klaim di luar `docs/perubahan-terhadap-m4.md`, tidak ada angka dampak yang belum diukur.
- [ ] Demo: maksimal 20 menit, suara anggota, semua fitur F-01 sampai F-14 muncul, kolase untuk F-05, F-06 dan F-07, F-04 dan F-14.
- [ ] Presentasi: maksimal 10 menit, semua wajah tampil bersama slide, semua anggota berbicara.
- [ ] Gabungan: maksimal 30 menit, 1080p, diunggah *Unlisted*, judul persis, tautan bisa diputar.
- [ ] Tautan video sudah diberikan ke Dokumen-1 untuk Lampiran.
