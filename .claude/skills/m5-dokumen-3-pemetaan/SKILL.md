---
name: m5-dokumen-3-pemetaan
description: Panduan Dokumen-3 untuk Milestone 5 IF3141 K02-G02 - menulis Bab I.3 sampai I.5 (Tabel 1.1 pemetaan kebutuhan fungsional, Tabel 1.2 pemetaan use case, Tabel 1.3 hasil implementasi), lalu merakit seluruh dokumen M5 menjadi PDF final. Pakai bila kamu pemegang pemetaan dan perakitan.
---

# Dokumen-3: Bab I.3 sampai I.5 dan perakitan dokumen

Baca `m5-panduan-umum` dulu (aturan, format, nama berkas). Skill ini hanya untuk bagianmu. Semua langkah bisa dikerjakan manual.

## Bagianmu di dokumen M5

| Bagian | Isi | Hasil |
|---|---|---|
| **I.3 Pemetaan Fitur dengan Kebutuhan Fungsional** | **Tabel 1.1** | Tabel fitur ke FR M3 |
| **I.4 Pemetaan Fitur dengan *Use Case*** | **Tabel 1.2** | Tabel fitur ke UC M4 |
| **I.5 Hasil Implementasi** | Paragraf *bridging* dan **Tabel 1.3** | Tabel layar dengan gambar |
| **Perakitan** | Cover, log perubahan, daftar isi, gambar, tabel, penggabungan teks Dokumen-1 dan Dokumen-2, PDF final | `IF3141 - Milestone 5 - K02 - G02.pdf` |

Dokumen-1 menulis I.1 Fitur dan Lampiran, Dokumen-2 menulis I.2 Cara Penggunaan. Kamu menyatukan semuanya. Pekerjaan tabelmu bisa dimulai sekarang tanpa menunggu mereka, perakitan menunggu bagian mereka selesai.

## Bahan

- `docs/fitur.md`: tabel fitur (SRS-ID, *use case*) dan tabel layar P-01 sampai P-42 beserta berkas gambar.
- Dokumen M3 tabel *Functional Requirement* dan M4 tabel *Use Case* di Drive tim. **Salin kalimat persis**, jangan mengarang ulang.
- `docs/perubahan-terhadap-m4.md` bagian 2 untuk F-14 yang bukan UC tersendiri.
- Templat dokumen M5 `[MAKE A COPY] IF3141 - Milestone 5 - KYY - GZZ` di Drive tugas besar. Salin, jangan edit aslinya.

## Tabel 1.1 Pemetaan Fitur dengan *Functional Requirements*

Judul `Tabel 1.1 Tabel Pemetaan Fitur Sistem dengan Functional Requirements` memakai *Heading 4*, rata kiri. Kolom: Feature-ID, Nama Fitur, SRS-ID, *Functional Requirements*, Operasi yang Digunakan. Kolom *Functional Requirements* **disalin persis dari tabel FR M3**. Isi awal kolom lain:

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
| F-11 | Melihat Dasbor Operasional | FR-11 | Menampilkan dasbor dan pivot dengan *filter* tanggal, menu, bahan |
| F-12 | Mengekspor Rekap Bulanan | FR-12 | Menyusun rekap bulanan, ekspor Excel, cetak PDF |
| F-13 | Mengelola Akun dan Hak Akses | FR-13 | Membuat, mengubah, mengarsipkan akun; mengatur hak akses per peran; masuk ke sistem |
| F-14 | Menyetujui Penyesuaian Stok | FR-04, FR-08 | Menyetujui atau menolak penyesuaian dengan selisih > 10% |

F-14 memakai dua SRS-ID. Tulis sebagai dua baris atau satu baris dengan dua ID, pilih satu gaya dan konsisten. Panduan templat meminta setiap fitur merujuk **secara eksplisit** ke FR, jadi jangan ada baris tanpa SRS-ID.

## Tabel 1.2 Pemetaan Fitur dengan *Use Case*

Judul `Tabel 1.2 Tabel Pemetaan Fitur dan Use Case`. Kolom: ID, Nama Fitur, *Use Case*. F-01 sampai F-13 sama dengan UC-01 sampai UC-13 di M4, nama *use case* disalin dari tabel *Use Case* M4. F-14 dipetakan ke UC-04 dan UC-08 (penyesuaian selisih besar). Tulis satu paragraf pengantar di bawah *Heading 2* sebelum tabel.

Login bukan *use case* tersendiri di M4 (ditulis sebagai *entry condition*), jadi layar masuk dijelaskan di F-13.

## Tabel 1.3 Hasil Implementasi

Mulai dengan **paragraf *bridging*** yang menggantikan paragraf instruksi templat: jelaskan bahwa tabel ini mendokumentasikan layar sistem, dikelompokkan per fitur, dan bahwa data pada layar adalah data uji. Contoh:

> Tabel 1.3 mendokumentasikan antarmuka sistem yang telah diimplementasikan. Setiap baris memuat ID layar, tangkapan layar, fitur yang terkait, dan penjelasan fungsi layar beserta peran yang mengaksesnya. Seluruh data yang tampil adalah data uji.

Kolom templat: ID Layar/Page, Hasil Layar, Fitur Terkait, Penjelasan. Isi dari tabel layar di `docs/fitur.md` (P-01 sampai P-42, kolom Berkas berisi gambar). Penjelasan satu sampai dua kalimat: fungsi layar dan peran. Boleh memilih sebagian layar penting asal **setiap fitur punya minimal satu layar**. Jaga ukuran gambar seragam supaya halaman tidak melebar.

Catatan: gambar bawaan (P-05 sampai P-14, P-18 sampai P-20, P-28 sampai P-35 di `docs/img/bawaan/`) memakai data uji M4, misalnya pesanan P00001. Gambar custom memakai basis data bersih hasil `scripts/siapkan_database.sh`. Tulis keterangan ini di paragraf *bridging*.

## Merakit dokumen

Urutan di dokumen akhir mengikuti templat, jangan diubah:

1. Cover: ganti `<Nama Dosen>`, tanggal pembaruan, `Kelompok 02 - K02`, dan nama serta NIM kelima anggota.
2. Hapus halaman Log Perubahan Dokumen dan halaman README templat bila sudah selesai (templat menyuruh begitu), serta semua paragraf instruksi berwarna merah, biru, dan kuning.
3. Daftar Isi (*Heading 1* sampai 3), Daftar Gambar (*Heading 5*), Daftar Tabel (*Heading 4*): sisipkan lewat fitur Google Docs, lalu **perbarui** sebelum ekspor.
4. Bab I berisi I.1 (Dokumen-1), I.2 (Dokumen-2), I.3 sampai I.5 (kamu), lalu Lampiran (Dokumen-1).
5. Periksa nomor gambar dan tabel berurutan tanpa duplikat.
6. Periksa format dengan `m5-panduan-umum`: IBM Plex Sans 11 pt, istilah asing miring, judul tabel *Heading 4* rata kiri, judul gambar *Heading 5* rata tengah, tidak ada sisa warna templat.
7. Ekspor ke PDF dan beri nama `IF3141 - Milestone 5 - K02 - G02.pdf`. Periksa halaman demi halaman: gambar tidak terpotong, tabel tidak terbelah di tengah baris, tidak ada halaman kosong.

Serahkan PDF final ke orang revisi akbar (untuk digabung) dan ke Demo-dan-Slide (untuk tautan di lampiran).

## Daftar periksa

- [ ] Tabel 1.1: 14 fitur, setiap baris punya SRS-ID, kalimat FR disalin persis dari M3.
- [ ] Tabel 1.2: UC disalin persis dari M4, F-14 dipetakan ke UC-04 dan UC-08.
- [ ] Tabel 1.3: setiap fitur punya minimal satu layar, ada paragraf *bridging* dan keterangan data uji.
- [ ] Cover lengkap (dosen, tanggal, nama dan NIM semua anggota). Halaman log dan README templat sudah dihapus.
- [ ] Daftar isi, gambar, dan tabel sudah diperbarui sebelum ekspor.
- [ ] Nama berkas PDF sesuai `m5-panduan-umum`.
