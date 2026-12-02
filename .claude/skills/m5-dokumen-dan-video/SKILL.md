---
name: m5-dokumen-dan-video
description: Panduan tiga orang pengerja Milestone 5 (M5-1, M5-2, M5-3) untuk menulis dokumen Implementasi Sistem Informasi, slide presentasi, video demo, dan video presentasi Warung Insinyur. Pakai dengan menyebut nomor orang (1, 2, atau 3) dan fitur yang dipegang.
---

# Dokumen M5, slide, dan video

Baca `m5-panduan-umum` dulu (peran, aturan, format, nama berkas). Panduan ini langsung ke pekerjaan. Semua langkah bisa dikerjakan manual.

Bahan yang dipakai:
- `docs/fitur.md`: daftar fitur F-01 sampai F-14, aturan bisnis, dan daftar layar P-01 sampai P-42 beserta berkas gambarnya.
- `docs/img/` dan `docs/img/bawaan/`: tangkapan layar siap pakai.
- README bagian Cara Menjalankan Sistem: alur demo per peran.
- Template dokumen M5 `[MAKE A COPY] IF3141 - Milestone 5 - KYY - GZZ` di Drive tugas besar (bukan di repositori). Salin, jangan edit aslinya.
- Dokumen M3 (tabel *Functional Requirement*) dan M4 (daftar *use case*) di Drive tim, untuk menyalin kalimat persisnya.

## Pembagian fitur

| Orang | Fitur untuk dokumen | Pekerjaan tambahan |
|---|---|---|
| **M5-1** | F-01, F-02, F-03, F-09, F-10 (semuanya fitur bawaan Odoo) | Slide presentasi |
| **M5-2** | F-04, F-05, F-06, F-07, F-14 (kebanyakan custom) | Rekaman dan penyuntingan video demo |
| **M5-3** | F-08, F-11, F-12, F-13 | Perakitan dokumen M5, video presentasi, penggabungan video, unggah YouTube |

Setiap orang menulis **dua bagian** untuk fiturnya sendiri lalu menyerahkannya ke M5-3: narasi di Bab I.1 dan langkah penggunaan di Bab I.2. M5-3 menyusun tabel dan lampiran.

## Struktur dokumen M5 (dari template)

| Bagian | Isi | Siapa |
|---|---|---|
| I.1 Fitur | Satu sub-subbab per fitur (I.1.1, I.1.2, ...). Narasi minimal satu paragraf berisi **tujuan, masukan, proses, keluaran**, plus minimal 1 tangkapan layar | Pemilik fitur |
| I.2 Cara Penggunaan | Satu sub-subbab per fitur (I.2.1, ...). Langkah bernomor, **gambar untuk setiap perubahan kondisi**, sebaiknya disunting (panah, *zoom*, teks) | Pemilik fitur |
| I.3 Pemetaan Fitur dengan Kebutuhan Fungsional | **Tabel 1.1** | M5-3 |
| I.4 Pemetaan Fitur dengan *Use Case* | **Tabel 1.2** | M5-3 |
| I.5 Hasil Implementasi | Paragraf *bridging*, lalu **Tabel 1.3** (ID layar, hasil layar, fitur terkait, penjelasan) | M5-3, bahan dari semua |
| Lampiran | Tabel pengujian, tautan repositori, tautan video, dan lain-lain | M5-3 |

Urutan subbab pada template tertulis Fitur, Cara Penggunaan, lalu dua pemetaan, lalu Hasil Implementasi. Ikuti urutan template, jangan diubah.

Judul sub-subbab fitur: `Fitur 6 : Mengimpor Penjualan Harian (F-06)`. Judul gambar: `Gambar 1.x Fitur Impor Penjualan` (rata tengah). Judul tabel `Tabel 1.x ...` (rata kiri). Nomor gambar dan tabel berurutan di seluruh dokumen. Format ada di `m5-panduan-umum`.

### Menulis narasi fitur (I.1)

Satu paragraf padat yang menjawab empat hal: tujuan fitur, masukan dari pengguna, proses yang dilakukan sistem, keluarannya. Rujuk aturan bisnis M3 (misalnya selisih > 2%, tanggal ganda). Contoh untuk F-06:

> Fitur impor penjualan memastikan penjualan harian dari POS tercatat di sistem tanpa input ulang dan tanpa pencatatan ganda. Kasir mengunggah berkas CSV penjualan satu hari yang berisi tanggal, nama menu, jumlah, dan nilai penjualan. Sistem memeriksa templat berkas, kesesuaian nama menu dengan data menu di Odoo, jumlah, serta apakah tanggal tersebut sudah pernah diimpor. Bila ada satu saja baris yang tidak valid atau tanggalnya sudah pernah diimpor, seluruh berkas ditolak dan sistem menampilkan pesan galat per baris tanpa menyimpan data penjualan. Bila valid, sistem menyimpan baris penjualan per menu, lalu menguraikan setiap menu menjadi bahan sesuai takaran sehingga stok bahan berkurang otomatis. Keluarannya berupa dokumen impor berstatus *Berhasil* atau *Ditolak*, detail penjualan per menu, dan pemakaian bahan teoretis hari tersebut.

Gambar yang dipakai: lihat kolom Fitur di tabel layar `docs/fitur.md`.

### Menulis cara penggunaan (I.2)

Langkah bernomor yang menyebut nama menu persis seperti di layar (bahasa Indonesia), peran yang masuk, dan hasil tiap langkah. Contoh untuk F-06:

1. Masuk sebagai Kasir, lalu buka **Warung Insinyur › Impor Penjualan** dan klik **Baru**. (Gambar: menu aplikasi)
2. Klik kolom **Berkas CSV** dan pilih berkas penjualan hari itu. (Gambar: berkas dipilih)
3. Klik **Impor**. Status berubah menjadi *Berhasil* dan detail penjualan muncul. (Gambar: hasil)
4. Buka tab **Pemakaian Bahan Teoretis** untuk melihat bahan yang terpakai.
5. Bila status *Ditolak*, baca **Pesan Galat**, perbaiki berkas, lalu buat impor baru. (Gambar: pesan galat)

Sunting gambar langkah (panah, *zoom* ke tombol) dengan alat bebas. Simpan hasil suntingan di Drive tim, jangan di repositori.

### Tabel 1.1 Pemetaan Fitur dengan *Functional Requirements*

Kolom: Feature-ID, Nama Fitur, SRS-ID, *Functional Requirements*, Operasi yang Digunakan. **Salin kalimat FR persis dari tabel *Functional Requirement* M3**. Isi awal:

| Feature-ID | Nama Fitur | SRS-ID | Operasi yang digunakan |
|---|---|---|---|
| F-01 | Mengelola Data Bahan | FR-01 | Menambah, mengubah, mengarsipkan bahan dan lokasi simpan |
| F-02 | Mengelola Data *Supplier* | FR-02 | Menambah, mengubah *supplier* dan harga beli per bahan |
| F-03 | Mengelola Takaran Bahan per Menu | FR-03 | Menyimpan, mengubah *bill of materials* jenis *kit* |
| F-04 | Mencatat Hitung Stok *Closing* | FR-04 | Menyimpan hasil hitung, membandingkan dengan stok tercatat, menerapkan atau menahan penyesuaian |
| F-05 | Mencatat Penerimaan Barang | FR-05 | Memvalidasi penerimaan, penerimaan sebagian, *backorder* |
| F-06 | Mengimpor Penjualan Harian | FR-06 | Mengunggah, memvalidasi, dan menyimpan berkas penjualan; menolak tanggal ganda |
| F-07 | Menghitung Pemakaian Bahan Teoretis | FR-07 | Menguraikan menu menjadi bahan dan mengurangi stok |
| F-08 | Melihat Laporan Selisih Stok | FR-08 | Menampilkan selisih jumlah dan persen, menandai > 2% |
| F-09 | Mengatur Batas Stok dan Draf Pesanan Pembelian | FR-09 | Menetapkan minimum dan maksimum, membuat draf pesanan |
| F-10 | Mengonfirmasi Pesanan Pembelian | FR-10 | Mengonfirmasi pesanan dan mencetak PDF |
| F-11 | Melihat Dasbor Operasional | FR-11 | Menampilkan dasbor dan pivot dengan filter tanggal, menu, bahan |
| F-12 | Mengekspor Rekap Bulanan | FR-12 | Menyusun rekap bulanan, ekspor Excel, cetak PDF |
| F-13 | Mengelola Akun dan Hak Akses | FR-13 | Membuat, mengubah, mengarsipkan akun; mengatur hak akses per peran; masuk ke sistem |
| F-14 | Menyetujui Penyesuaian Stok | FR-04, FR-08 | Menyetujui atau menolak penyesuaian dengan selisih > 10% |

F-14 memakai dua SRS-ID (FR-04 dan FR-08). Tulis sebagai dua baris atau satu baris dengan dua ID, pilih satu gaya dan konsisten.

### Tabel 1.2 Pemetaan Fitur dan *Use Case*

Kolom: ID, Nama Fitur, *Use Case*. F-01 sampai F-13 sama dengan UC-01 sampai UC-13 di M4 (nama *use case* disalin dari tabel *Use Case* M4). F-14 dipetakan ke UC-04 dan UC-08.

### Tabel 1.3 Hasil Implementasi

Satu baris per layar: ID layar (P-xx, ikuti `docs/fitur.md`), gambar, fitur terkait (F-xx), penjelasan satu sampai dua kalimat (fungsi layar dan peran). Tulis paragraf *bridging* sebelum tabel. Boleh memilih sebagian layar penting asal setiap fitur punya minimal satu layar.

### Catatan jujur untuk dokumen

- Layar fitur bawaan (F-01, F-02, F-03, F-05, F-09, F-10) memakai tangkapan dari prototipe M4 di `docs/img/bawaan/`. Bila ada layar yang berbeda dari yang tampil di aplikasi sekarang, ambil ulang secara manual.
- Fitur yang masih bisa dikembangkan dan keterbatasan ada di README bagian Kesimpulan dan `docs/perubahan-terhadap-m4.md` bagian 4. Jangan diklaim terpenuhi.

## Slide presentasi (tugas M5-1)

Aturan panduan: **maksimal 10 slide di luar cover dan lampiran**, bahasa Indonesia, format PDF, bentuk *pitch deck* atau *detailed deck*. Penilaian: kesesuaian pedoman, warna, keterbacaan, tata letak, kualitas isi. Konten minimal:

| Slide | Isi | Sumber |
|---|---|---|
| 1 | Profil dan strategi perusahaan | M1 |
| 2 | Kondisi operasional saat ini | M1 |
| 3 | Analisis lingkungan bisnis | M1 |
| 4 | Analisis masalah dan peluang | M1 |
| 5 | Analisis kesenjangan dan kebutuhan | M2 |
| 6 | Deskripsi solusi terpilih dan alasannya | M2 |
| 7 | Analisis kebutuhan sistem dan gambaran umum sistem | M3 |
| 8 | Rancangan desain (STD, DFD, ERD, *use case*, *sequence diagram*) | M4 |
| 9 | Hasil implementasi (layar utama, aturan 2% dan 10%, hak akses) | repositori, `docs/fitur.md` |
| 10 | Dampak, keterbatasan, dan rencana lanjutan | README Kesimpulan |

Gunakan satu pesan per slide, diagram dan tangkapan layar besar, teks seminimal mungkin. Cover dan lampiran (misalnya tabel uji) tidak dihitung. Kumpulkan dalam PDF.

## Video

Panduan asisten: video gabungan **maksimal 30 menit** (presentasi maksimal 10, demo maksimal 20), disarankan 1080p, bahasa Indonesia, diunggah ke YouTube *Unlisted*.

### Video demo (tugas M5-2, maksimal 20 menit)

Syarat: *voice over* **suara anggota kelompok** (bukan AI), layar harus disunting (teks, panah, *zoom*), dan fitur yang melibatkan lebih dari satu peran **harus dikolase** layarnya.

Persiapan sebelum merekam:
1. `./scripts/siapkan_database.sh` untuk keadaan bersih (ulangi sebelum setiap pengambilan).
2. Siapkan beberapa jendela peramban atau profil berbeda, masing-masing masuk sebagai satu peran.
3. Siapkan `custom_addons/warung_operasional/sample/penjualan_2026-11-20.csv` dan `penjualan_2026-11-21_galat.csv`.

Usulan skenario (total di bawah 20 menit):

| Menit | Fitur | Peran di layar | Kolase |
|---|---|---|---|
| 0:00 | Pembuka, layar masuk, menu per peran (F-13) | Semua | Kasir dan Supervisor berdampingan: menu berbeda |
| 1:30 | Data induk: bahan, supplier, takaran (F-01, F-02, F-03) | Supervisor, Head Store | Tidak perlu |
| 4:30 | Batas stok, draf pesanan, konfirmasi dan PDF (F-09, F-10) | Supervisor | Tidak perlu |
| 7:00 | Penerimaan barang sebagian (F-05) | Penanggung Jawab Stok, Supervisor | Ya: penerimaan di satu layar, status pesanan di layar Supervisor |
| 8:30 | Impor penjualan, ditolak, pemakaian teoretis (F-06, F-07) | Kasir, Supervisor | Ya: Kasir impor, Supervisor melihat stok bahan berkurang |
| 12:00 | Hitung stok, selisih > 10%, persetujuan (F-04, F-14) | Penanggung Jawab Stok, Supervisor | Ya: penghitung tidak melihat selisih, Supervisor menyetujui |
| 15:30 | Laporan selisih, dasbor, rekap bulanan (F-08, F-11, F-12) | Head Store, Owner, Supervisor | Tidak perlu |
| 18:30 | Penutup dan batasan akses (Kasir tidak dapat membuka laporan) | Kasir | Tidak perlu |

Penyuntingan: teks judul tiap fitur (F-xx), panah ke tombol yang ditekan, *zoom* ke pesan galat dan kolom selisih, transisi sederhana. Jangan hanya mengandalkan suara.

### Video presentasi (tugas M5-3, maksimal 10 menit)

- Layar harus menampilkan **wajah semua anggota** dan slide yang sedang dibahas secara bersamaan. Siapkan tata letak (misalnya slide besar, kolom wajah di tepi).
- Bawakan seperti *pitching* ke klien, bukan membaca slide. Bagi giliran bicara per slide supaya semua anggota tampil.
- Gabungkan dengan video demo menjadi satu video, tambahkan transisi bila perlu, ekspor 1080p.

### Mengunggah

1. Unggah ke kanal YouTube perwakilan, visibilitas **Unlisted**.
2. Judul persis: `IF3141 || Demo Implementasi Hasil Sistem Informasi || Kelompok 02 Kelas 02`.
3. Kumpulkan tautannya lewat formulir tugas besar bersama tautan repositori dan berkas PDF.

## Daftar periksa sebelum menyerahkan

- [ ] Setiap fitur F-01 sampai F-14 punya narasi (I.1), langkah dengan gambar (I.2), dan layar di Tabel 1.3.
- [ ] Tabel 1.1 dan 1.2 memakai kalimat persis dari M3 dan M4.
- [ ] Format sesuai `m5-panduan-umum` (miring, judul, font), daftar isi, gambar, dan tabel sudah diperbarui, paragraf instruksi templat dihapus.
- [ ] Data pada layar diberi keterangan data uji.
- [ ] Slide maksimal 10 di luar cover dan lampiran, PDF.
- [ ] Video: demo maksimal 20 menit, presentasi maksimal 10 menit, total maksimal 30 menit, 1080p, semua wajah tampil, suara anggota asli.
- [ ] Nama berkas sesuai tabel di `m5-panduan-umum`.
