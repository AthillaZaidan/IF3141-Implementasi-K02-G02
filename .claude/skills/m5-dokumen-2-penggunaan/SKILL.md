---
name: m5-dokumen-2-penggunaan
description: Panduan Dokumen-2 untuk Milestone 5 IF3141 K02-G02 - menulis Bab I.2 Cara Penggunaan (langkah bernomor dengan gambar untuk 14 fitur) dan menyunting tangkapan layar. Pakai bila kamu pemegang bagian Cara Penggunaan.
---

# Dokumen-2: Bab I.2 Cara Penggunaan

Baca `m5-panduan-umum` dulu (aturan, format, nama berkas). Skill ini hanya untuk bagianmu. Semua langkah bisa dikerjakan manual.

## Bagianmu di dokumen M5

**I.2 Cara Penggunaan**: 14 sub-subbab (I.2.1 sampai I.2.14), satu per fitur F-01 sampai F-14. Ini bagian yang paling banyak gambarnya, karena panduan mewajibkan **satu gambar untuk setiap perubahan kondisi** dan menyarankan gambar disunting (panah, *zoom*, teks).

Pemegang lain: Dokumen-1 menulis I.1 Fitur dan Lampiran, Dokumen-3 menulis I.3 sampai I.5 dan merakit dokumen. Nomor gambar: Dokumen-1 memakai Gambar 1.1 sampai 1.14, kamu mulai dari **Gambar 1.15** dan lanjut berurutan. Beri tahu Dokumen-3 nomor terakhirmu supaya Tabel 1.3 tidak bentrok.

## Bahan

- `docs/fitur.md`: tabel layar P-01 sampai P-42 beserta berkas gambar.
- `docs/img/` dan `docs/img/bawaan/`: tangkapan layar siap pakai.
- README bagian Cara Menjalankan Sistem, Langkah 5 sampai 10, sudah berisi langkah fitur custom lengkap dengan gambar. Salin gayanya.
- Aplikasi sendiri bila perlu gambar tambahan: `./scripts/siapkan_database.sh`, lalu masuk sesuai README bagian Kredensial.

## Format satu fitur

Judul: `Fitur 6 : Mengimpor Penjualan Harian (F-06)` memakai *Heading 3*. Awali dengan satu kalimat pengantar yang menyebut peran dan tujuan, lalu langkah bernomor. Tiap langkah menyebut:

- peran yang sedang masuk,
- nama menu atau tombol **persis seperti di layar** (bahasa Indonesia),
- hasilnya.

Setelah langkah yang mengubah kondisi layar, sisipkan gambar berjudul `Gambar 1.x Cara Penggunaan Fitur Impor Penjualan: Berkas Dipilih` (*Heading 5*, rata tengah). Paragraf dan poin boleh digabung.

Contoh F-06 (peran Kasir):

1. Masuk sebagai Kasir, buka **Warung Insinyur › Impor Penjualan**, lalu klik **Baru**.
2. Pilih berkas CSV penjualan pada kolom **Berkas CSV**. (Gambar: berkas dipilih)
3. Klik **Impor**. Status berubah menjadi *Berhasil* dan enam menu tersimpan. (Gambar: hasil berhasil)
4. Buka tab **Pemakaian Bahan Teoretis** untuk melihat bahan yang terpakai. (Gambar)
5. Bila status *Ditolak*, baca **Pesan Galat**, perbaiki berkas, lalu buat impor baru. (Gambar: pesan galat)

## Langkah per fitur

Nama menu di bawah mengikuti aplikasi. Kolom Gambar mengacu ke ID layar di `docs/fitur.md`. Untuk fitur bawaan Odoo (F-01, 02, 03, 05, 09, 10) nama menu mengikuti bahasa Odoo yang terpasang. Periksa dulu di aplikasi karena beberapa istilah bisa sedikit berbeda dari tulisan di bawah, dan ambil ulang gambar bila layarnya berbeda.

| Fitur | Peran | Langkah inti | Gambar |
|---|---|---|---|
| F-01 Data Bahan | Supervisor, *Head Store* | Buka **Inventaris › Produk › Produk**, klik **Baru**, isi nama, kategori Bahan Baku, satuan, lalu simpan. Lokasi penyimpanan ada di menu **Konfigurasi** aplikasi Inventaris | P-08 sampai P-10 |
| F-02 Data *Supplier* dan Harga | Supervisor | Buka **Pembelian › Pesanan › Vendor**, isi data *supplier*, lalu pada bahan isi tab **Pembelian** untuk harga dan lead time | P-11, P-12 |
| F-03 Takaran Menu | *Head Store*, Supervisor | Buka **Produksi › Produk › Daftar Kebutuhan Material**, pilih menu, jenis *kit*, tambah baris bahan dan jumlah per porsi | P-13, P-14 |
| F-04 Hitung Stok | Penanggung Jawab Stok | Buka **Warung Insinyur › Hitung Stok**, klik **Baru**, isi bahan, lokasi, jumlah terhitung, lalu simpan. Tunjukkan status berubah dan layar tidak menampilkan stok tercatat | P-15 sampai P-17 |
| F-05 Penerimaan Barang | Penanggung Jawab Stok | Buka **Inventaris › Operasi › Transfer › Penerimaan**, pilih penerimaan, isi jumlah diterima, **Validasi**, pilih **Buat *Backorder*** bila sebagian | P-18 sampai P-20 |
| F-06 Impor Penjualan | Kasir | Seperti contoh di atas, ditambah impor ulang tanggal sama (ditolak) dan berkas dengan "Mie Ayam" (ditolak) | P-21 sampai P-25 |
| F-07 Pemakaian Teoretis | Supervisor atau Kasir | Setelah impor berhasil buka tab **Pemakaian Bahan Teoretis**. Pemakaian per bahan juga ada di **Warung Insinyur › Pelaporan › Pemakaian Bahan** | P-26 |
| F-08 Laporan Selisih | *Head Store*, Owner, Supervisor | Buka **Warung Insinyur › Pelaporan › Laporan Selisih Stok**. Jelaskan baris kuning dan merah, pakai *filter* **Selisih > 2%** dan **Selisih > 10%**, lalu tampilan pivot | P-27, P-28 |
| F-09 Batas Stok dan Draf Pesanan | Supervisor | Buka **Inventaris › Operasi › Replenishment**, isi minimum dan maksimum, buat draf pesanan, lalu buka daftar draf | P-29 sampai P-31 |
| F-10 Konfirmasi Pesanan dan PDF | Supervisor | Buka draf pada **Pembelian › Pesanan › Request for Quotation**, klik **Konfirmasi Pesanan**, lalu **Cetak** untuk PDF | P-32, P-33 |
| F-11 Dasbor | Owner, Supervisor, *Head Store* | Buka aplikasi **Dashboard** lalu **Warung Insinyur › Pelaporan › Penjualan per Menu** (pivot dan grafik) dan **Pemakaian Bahan** | P-34 sampai P-37 |
| F-12 Rekap Bulanan | Supervisor | Buka **Warung Insinyur › Pelaporan › Rekap Bulanan**, pilih bulan, pakai **Aksi › Ekspor** untuk Excel dan **Cetak › Rekap Bulanan (PDF)** | P-38, P-39 |
| F-13 Akun dan Hak Akses | Supervisor, semua peran | Buka layar masuk, masuk dengan tiap akun dan tunjukkan menu aplikasi berbeda. Buka **Pengaturan › Pengguna** untuk daftar dan hak akses | P-01 sampai P-07 |
| F-14 Persetujuan Penyesuaian | Supervisor | Buka **Warung Insinyur › Persetujuan Penyesuaian**, buka baris menunggu, klik **Setujui dan Terapkan** atau **Tolak**, tunjukkan status akhir | P-40 sampai P-42 |

## Menyunting gambar

Panduan menyarankan: teks deskriptif, tanda panah atau penunjuk, dan *zoom* ke area yang perlu disorot. Alat bebas (Google Slides, Canva, Figma, Preview). Aturan praktis:

- Satu sorotan per gambar. Lingkari tombol yang diklik langkah itu atau beri nomor langkah pada gambar.
- Semua data di aplikasi adalah data uji, jadi tidak ada data pribadi di layar. Tulis keterangan data uji di dokumen.
- Resolusi cukup agar teks terbaca setelah dikecilkan di dokumen (lebar sekitar 15 cm).
- Simpan hasil suntingan di Drive tim, **bukan di repositori** publik. Berkas asli di `docs/img/` tidak diubah.

## Daftar periksa

- [ ] 14 fitur punya langkah bernomor, menyebut peran dan nama menu persis.
- [ ] Setiap perubahan kondisi punya gambar, disunting (panah, *zoom*, atau teks).
- [ ] Judul gambar `Gambar 1.x Cara Penggunaan Fitur ...`, nomor berurutan mulai 1.15, tanpa bentrok.
- [ ] Fitur dengan banyak peran (F-05, F-06 dengan Supervisor, F-04 dan F-14) menyebut peran yang berbeda pada langkah yang tepat.
- [ ] Format sesuai `m5-panduan-umum`: istilah asing miring, *Heading 3* tegak.
- [ ] Hasil dan nomor gambar terakhir diserahkan ke Dokumen-3.
