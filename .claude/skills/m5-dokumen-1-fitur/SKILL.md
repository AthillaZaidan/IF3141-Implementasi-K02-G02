---
name: m5-dokumen-1-fitur
description: Panduan Dokumen-1 untuk Milestone 5 IF3141 K02-G02 - menulis Bab I.1 Fitur (narasi 14 fitur F-01 sampai F-14) dan Lampiran dokumen M5. Pakai bila kamu pemegang bagian Fitur dan Lampiran.
---

# Dokumen-1: Bab I.1 Fitur dan Lampiran

Baca `m5-panduan-umum` dulu (aturan, format, nama berkas). Skill ini hanya untuk bagianmu. Semua langkah bisa dikerjakan manual.

## Bagianmu di dokumen M5

| Bagian | Isi | Hasil |
|---|---|---|
| **I.1 Fitur** | 14 sub-subbab (I.1.1 sampai I.1.14), satu per fitur | Satu paragraf padat per fitur plus minimal 1 gambar berjudul |
| **Lampiran** | Ringkasan pengujian, tautan repositori, tautan video, batasan sistem | Tabel dan daftar tautan |

Pemegang lain: Dokumen-2 menulis I.2 Cara Penggunaan, Dokumen-3 menulis I.3 sampai I.5 dan merakit seluruh dokumen. Kamu menyerahkan hasilnya ke Dokumen-3 sebagai teks di Google Docs templat (salinan dari Drive tugas besar, jangan edit aslinya).

## Bahan

- `docs/fitur.md`: daftar fitur, aturan bisnis, dan daftar layar P-xx beserta berkas gambar.
- `docs/img/` (fitur custom) dan `docs/img/bawaan/` (fitur bawaan Odoo).
- Dokumen M3 tabel *Functional Requirement* dan dokumen M4 daftar *use case* di Drive tim, untuk menyalin istilah persis.
- `docs/perubahan-terhadap-m4.md` bagian 2 untuk fitur yang cara kerjanya berubah.

## Cara menulis satu fitur

Judul: `Fitur 6 : Mengimpor Penjualan Harian (F-06)` memakai *Heading 3*. Satu paragraf yang menjawab empat hal:

1. **Tujuan**: masalah yang diselesaikan fitur ini.
2. **Masukan**: apa yang diisi atau diunggah pengguna, dan siapa penggunanya.
3. **Proses**: apa yang dilakukan sistem, termasuk aturan bisnis yang berlaku.
4. **Keluaran**: apa yang dihasilkan dan di mana terlihat.

Lalu gambar dengan judul `Gambar 1.x Fitur Impor Penjualan` (*Heading 5*, rata tengah, nomor ditebalkan). Pakai gambar dari kolom "Berkas" di tabel layar `docs/fitur.md`. Nomor gambar berurutan di seluruh dokumen, jadi **koordinasikan dengan Dokumen-2 dan Dokumen-3** agar tidak bentrok: kamu memakai Gambar 1.1 sampai 1.14, Dokumen-2 mulai dari 1.15.

Contoh lengkap (F-06):

> Fitur impor penjualan memastikan penjualan harian dari POS tercatat di sistem tanpa input ulang dan tanpa pencatatan ganda. Kasir mengunggah berkas CSV penjualan satu hari yang berisi tanggal, nama menu, jumlah, dan nilai penjualan. Sistem memeriksa templat berkas, kesesuaian nama menu dengan data menu di Odoo, jumlah, serta apakah tanggal tersebut sudah pernah diimpor. Bila ada satu saja baris yang tidak valid atau tanggalnya sudah pernah diimpor, seluruh berkas ditolak dan sistem menampilkan pesan galat per baris tanpa menyimpan data penjualan. Bila valid, sistem menyimpan baris penjualan per menu, lalu menguraikan setiap menu menjadi bahan sesuai takaran sehingga stok bahan berkurang otomatis. Keluarannya berupa dokumen impor berstatus *Berhasil* atau *Ditolak*, detail penjualan per menu, dan pemakaian bahan teoretis hari tersebut.

## Bahan narasi 14 fitur

Pakai sebagai kerangka, tulis ulang jadi paragraf utuh dengan kalimatmu sendiri. Kolom Gambar mengacu ke ID layar di `docs/fitur.md`.

| Fitur | Tujuan | Masukan | Proses | Keluaran | Gambar |
|---|---|---|---|---|---|
| F-01 Mengelola Data Bahan | Menjaga daftar bahan dan lokasi simpan tetap akurat | Supervisor atau *Head Store* mengisi nama bahan, satuan, kategori Bahan Baku, lokasi | Odoo menyimpan produk bahan dan lokasi (*Kitchen*, *Bar*, Gudang) | Daftar 12 bahan dan lokasi penyimpanan | P-08 sampai P-10 |
| F-02 Mengelola Data *Supplier* dan Harga | Memusatkan data *supplier* dan harga beli per bahan | Supervisor mengisi nama, kontak *supplier*, harga dan lead time per bahan | Odoo menyimpan kontak dan harga *supplier* pada bahan | *Supplier* dan harga yang dipakai draf pesanan | P-11, P-12 |
| F-03 Mengelola Takaran Bahan per Menu | Menjadikan takaran satu porsi menu sebagai dasar hitungan pemakaian | *Head Store* atau Supervisor memilih menu dan mengisi bahan beserta jumlah per porsi | Odoo menyimpan *bill of materials* jenis *kit* (menu terurai menjadi bahan saat dijual) | Takaran 6 menu yang dipakai F-07 | P-13, P-14 |
| F-04 Mencatat Hitung Stok *Closing* | Mencatat hasil hitung fisik tanpa melihat stok tercatat (hitung buta) | Penanggung Jawab Stok mengisi bahan, lokasi, jumlah fisik | Sistem mengunci stok tercatat, menghitung selisih dan persen. Sampai 10% stok langsung disesuaikan, di atas 10% ditahan | Catatan hitung berstatus *Diterapkan* atau *Menunggu Tinjauan Supervisor* | P-15 sampai P-17 |
| F-05 Mencatat Penerimaan Barang | Mencatat barang yang diterima dari *supplier* | Penanggung Jawab Stok memilih pesanan dan mengisi jumlah diterima | Odoo memvalidasi penerimaan, mendukung penerimaan sebagian dan *backorder* | Stok bertambah dan status pesanan diperbarui | P-18 sampai P-20 |
| F-06 Mengimpor Penjualan Harian | (lihat contoh di atas) | Kasir mengunggah CSV | Validasi templat, menu, jumlah, tanggal ganda | Dokumen impor, detail penjualan, pemakaian | P-21 sampai P-25 |
| F-07 Menghitung Pemakaian Bahan Teoretis | Mengetahui bahan yang seharusnya terpakai dari penjualan | Tidak ada masukan, berjalan otomatis setelah impor berhasil | Sistem membuat dan memvalidasi dokumen pengiriman, menu terurai menjadi bahan, stok berkurang | Pemakaian bahan per impor (angka sama dengan tabel M4) | P-26 |
| F-08 Melihat Laporan Selisih Stok | Menemukan bahan yang stoknya tidak cocok | Owner, Supervisor, *Head Store* membuka laporan dan memakai *filter* | Sistem menampilkan stok tercatat, jumlah terhitung, selisih dan persen; baris kuning untuk > 2%, merah untuk > 10% | Laporan dan pivot selisih per bahan, lokasi, tanggal | P-27, P-28 |
| F-09 Mengatur Batas Stok dan Draf Pesanan Pembelian | Mencegah bahan habis dengan pemesanan ulang tepat waktu | Supervisor mengisi stok minimum dan maksimum per bahan | Odoo membandingkan stok dengan batas dan membuat draf pesanan per *supplier* | Draf pesanan pembelian | P-29 sampai P-31 |
| F-10 Mengonfirmasi Pesanan Pembelian | Mengubah draf menjadi pesanan resmi untuk *supplier* | Supervisor memeriksa draf lalu mengonfirmasi | Odoo mengubah status pesanan dan membuat dokumen PDF | Pesanan terkonfirmasi dan PDF yang dikirim lewat WhatsApp | P-32, P-33 |
| F-11 Melihat Dasbor Operasional | Memberi gambaran cepat kondisi stok, pembelian, dan penjualan | Owner, Supervisor, *Head Store* memilih periode, menu, atau bahan | Sistem meringkas data ke dasbor, pivot, dan grafik penjualan per menu serta pemakaian bahan | Dasbor persediaan, pembelian, penjualan per menu dengan jam transaksi | P-34 sampai P-37 |
| F-12 Mengekspor Rekap Bulanan | Menyiapkan rekap bagi Finance Grup Hotel tanpa penyusunan manual | Supervisor memilih bulan dan bahan | Sistem menyusun rekap per bulan dan bahan (pemakaian teoretis, penerimaan, selisih), tanpa data pengguna | Rekap yang bisa diekspor ke Excel dan dicetak ke PDF | P-38, P-39 |
| F-13 Mengelola Akun dan Hak Akses | Membatasi tiap orang hanya pada pekerjaannya | Supervisor membuat akun dan memilih peran; pengguna memasukkan surel dan kata sandi | Sistem mencocokkan kredensial dan menampilkan menu sesuai peran | Lima akun dan menu aplikasi per peran | P-01 sampai P-07 |
| F-14 Menyetujui Penyesuaian Stok | Mencegah selisih besar mengubah stok tanpa tinjauan | Supervisor membuka penyesuaian menunggu lalu memilih *Setujui dan Terapkan* atau *Tolak* | Bila disetujui stok disetel ke jumlah terhitung, bila ditolak stok tetap | Status *Disetujui* atau *Ditolak* beserta catatan | P-40 sampai P-42 |

Hal yang jangan ditulis: klaim yang belum terpenuhi. Rujuk `docs/perubahan-terhadap-m4.md` bagian 4 (persetujuan hari yang sama, 2FA, kinerja).

Untuk fitur bawaan (F-01, 02, 03, 05, 09, 10) sebutkan bahwa fitur memakai modul bawaan Odoo yang dikonfigurasi. Untuk fitur custom (F-04, 06, 07, 08, 11 sebagian, 12, 13 sebagian, 14) sebutkan modulnya, `warung_operasional`.

## Lampiran

Isi dokumen M5 bagian Lampiran:

1. **Tautan**: repositori GitHub `IF3141-Implementasi-K02-G02` dan tautan video YouTube (isi setelah video diunggah, tanya Demo-dan-Slide).
2. **Tabel pengujian otomatis**: 37 tes, 0 gagal.

| Kelas tes | Jumlah | Yang diuji |
|---|---|---|
| Impor penjualan | 12 | Enam menu tersimpan, pemakaian sama dengan hitungan manual, tanggal ganda ditolak, menu tidak dikenal, templat salah, jumlah atau tanggal atau waktu tidak valid, dua tanggal dalam satu berkas, berkas kosong, perbaikan lalu impor ulang, penjualan melebihi stok, penyimpanan zona waktu |
| Hitung stok | 12 | Batas 2% dan 10%, status menunggu, persetujuan dan penolakan, pemrosesan dua kali, riwayat pergerakan, stok nol, jumlah negatif |
| Akses | 8 | Penanggung Jawab Stok tidak membaca selisih, Kasir tidak membuka laporan, menu per peran |
| Rekap bulanan | 5 | Isi rekap, impor ditolak tidak masuk, hitung menunggu tidak masuk, tanpa data pribadi, akses per peran |

Cara menjalankan ada di README bagian Menjalankan Test. Tangkapan layar hasilnya ada di `docs/img/langkah-test-hasil.png`.

3. **Batasan sistem**: salin ringkas dari `docs/perubahan-terhadap-m4.md` bagian 4 dalam bentuk daftar.
4. **Catatan data uji**: sebutkan bahwa semua data pada layar adalah data uji.

## Daftar periksa

- [ ] 14 fitur punya narasi satu paragraf berisi tujuan, masukan, proses, keluaran.
- [ ] Tiap fitur punya minimal 1 gambar berjudul, nomor berurutan, tanpa bentrok dengan Dokumen-2.
- [ ] Format sesuai `m5-panduan-umum`: istilah asing miring, *Heading 3* tegak, judul gambar *Heading 5*.
- [ ] Tidak ada klaim di luar `docs/perubahan-terhadap-m4.md`.
- [ ] Lampiran memuat tautan repositori, tabel pengujian, batasan, dan catatan data uji.
- [ ] Hasil diserahkan ke Dokumen-3 sebelum perakitan.
