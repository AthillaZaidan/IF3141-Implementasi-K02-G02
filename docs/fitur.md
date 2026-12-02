# Daftar Fitur dan Layar (acuan Milestone 5)

Daftar ini dibekukan supaya dokumen Milestone 5, README, slide, dan video memakai ID yang sama. Jangan mengganti ID tanpa memberi tahu seluruh tim.

Aturan penomoran: **F-xx sama dengan UC-xx** di Milestone 4 (F-01 sampai F-13). F-14 adalah tambahan untuk aturan persetujuan penyesuaian stok.

## Tabel fitur

| ID | Fitur | SRS-ID | Use case M4 | Jenis | Aktor | Letak di Odoo |
|---|---|---|---|---|---|---|
| F-01 | Mengelola data bahan | FR-01 | UC-01 | Bawaan (dikonfigurasi) | Supervisor, Head Store | Inventaris › Produk › Produk |
| F-02 | Mengelola data supplier dan harga | FR-02 | UC-02 | Bawaan (dikonfigurasi) | Supervisor | Pembelian › Pesanan › Vendor |
| F-03 | Mengelola takaran bahan per menu | FR-03 | UC-03 | Bawaan (dikonfigurasi) | Head Store, Supervisor | Produksi › Produk › Daftar Kebutuhan Material (BoM kit) |
| F-04 | Mencatat hitung stok closing | FR-04 | UC-04 | **Custom** (`wi.hitung.stok`) | Penanggung Jawab Stok | Warung Insinyur › Hitung Stok |
| F-05 | Mencatat penerimaan barang dari supplier | FR-05 | UC-05 | Bawaan (dikonfigurasi) | Penanggung Jawab Stok | Inventaris › Operasi › Transfer › Penerimaan |
| F-06 | Mengimpor penjualan harian dari POS | FR-06 | UC-06 | **Custom** (`wi.impor.penjualan`) | Kasir | Warung Insinyur › Impor Penjualan |
| F-07 | Menghitung pemakaian bahan teoretis | FR-07 | UC-07 | **Custom** (otomatis dari F-06, `wi.pemakaian.teoretis`) | Sistem | Tab Pemakaian Bahan Teoretis pada impor, Pelaporan › Pemakaian Bahan |
| F-08 | Melihat laporan selisih stok | FR-08 | UC-08 | **Custom** (`wi.hitung.stok`, kolom selisih dan penanda) | Owner, Supervisor, Head Store | Warung Insinyur › Pelaporan › Laporan Selisih Stok |
| F-09 | Mengatur batas stok dan draf pesanan pembelian | FR-09 | UC-09 | Bawaan (dikonfigurasi) | Supervisor | Inventaris › Operasi › Replenishment |
| F-10 | Mengonfirmasi pesanan pembelian dan PDF | FR-10 | UC-10 | Bawaan (dikonfigurasi) | Supervisor | Pembelian › Pesanan › Request for Quotation |
| F-11 | Melihat dasbor operasional | FR-11 | UC-11 | Bawaan + **custom** (pivot dan grafik penjualan dan pemakaian) | Owner, Supervisor, Head Store | Dashboard, Warung Insinyur › Pelaporan |
| F-12 | Mengekspor rekap bulanan | FR-12 | UC-12 | **Custom** (`wi.rekap.bulanan`, tampilan SQL) | Supervisor | Warung Insinyur › Pelaporan › Rekap Bulanan |
| F-13 | Mengelola akun dan hak akses (termasuk masuk ke sistem) | FR-13 | UC-13 | Bawaan + **custom** (grup akses) | Supervisor | Pengaturan › Pengguna, layar masuk |
| F-14 | Menyetujui atau menolak penyesuaian stok selisih > 10% | FR-04, FR-08 (aturan OW-09, QR-1) | UC-04, UC-08 | **Custom** (`wi.penyesuaian.stok`) | Supervisor | Warung Insinyur › Persetujuan Penyesuaian |

Login bukan *use case* tersendiri di M4 (ditulis sebagai *entry condition*), jadi layar masuk dijelaskan di F-13.

## Aturan bisnis yang diimplementasikan di modul custom

| Aturan | Sumber | Perilaku di aplikasi |
|---|---|---|
| Berkas penjualan dengan tanggal yang sudah diimpor ditolak | QR-1, IO-02 | Impor ditolak seluruhnya, tidak ada data tersimpan, pesan galat memuat tanggalnya |
| Nama menu tidak dikenal, jumlah tidak valid, templat salah | FR-06 | Impor ditolak seluruhnya dengan pesan galat per baris |
| Pemakaian teoretis dari takaran menu | FR-07, QR-7 | Setiap menu terjual diuraikan menjadi bahan, stok berkurang dari lokasi bahan |
| Selisih > 2% ditandai | OW-09, FR-08 | Kolom penanda dan *filter* di laporan selisih |
| Selisih > 10% ditahan sampai Supervisor setuju | OW-09, QR-1 | Status Menunggu Tinjauan Supervisor, stok belum berubah |
| Penanggung Jawab Stok tidak boleh melihat selisih | QR-2 | Kolom selisih disembunyikan dan ditolak di tingkat model |
| Hasil hitung tidak dapat diubah setelah tersimpan | QR-4 | Hanya Supervisor penyetuju atau proses sistem yang boleh mengubah |
| Rekap bulanan tanpa data pribadi | QR-3, CR-2 | Tampilan SQL tanpa kolom pengguna atau kontak |
| Format tanggal DD-MM-YYYY | CR-4 | Diatur saat instalasi untuk bahasa Indonesia |

## Daftar layar (acuan Tabel 1.3 dokumen M5)

Gambar di folder `docs/img/` dibuat otomatis oleh `scripts/screenshots/ambil_screenshot.py`. Gambar di `docs/img/bawaan/` diambil dari prototipe M4 dan hanya memuat fitur bawaan Odoo. ID layar di bawah ini usulan, boleh diurutkan ulang saat menyusun dokumen.

| ID | Layar | Fitur | Berkas |
|---|---|---|---|
| P-01 | Layar masuk | F-13 | `docs/img/F13-01-layar-masuk.png` |
| P-02 | Menu aplikasi Kasir | F-13 | `docs/img/F13-02-aplikasi-kasir.png` |
| P-03 | Menu aplikasi Penanggung Jawab Stok | F-13 | `docs/img/F13-03-aplikasi-pjstok.png` |
| P-04 | Menu aplikasi Head Store | F-13 | `docs/img/F13-04-aplikasi-headstore.png` |
| P-05 | Beranda Supervisor | F-13 | `docs/img/bawaan/01_beranda_supervisor.png` |
| P-06 | Daftar pengguna | F-13 | `docs/img/bawaan/14_uc13_daftar_pengguna.png` |
| P-07 | Hak akses pengguna Kasir | F-13 | `docs/img/bawaan/15_uc13_hak_akses_kasir.png` |
| P-08 | Daftar bahan | F-01 | `docs/img/bawaan/02_uc01_daftar_bahan.png` |
| P-09 | Formulir bahan | F-01 | `docs/img/bawaan/03_uc01_form_bahan.png` |
| P-10 | Lokasi penyimpanan | F-01 | `docs/img/bawaan/04_uc01_lokasi_penyimpanan.png` |
| P-11 | Formulir supplier | F-02 | `docs/img/bawaan/05_uc02_form_supplier.png` |
| P-12 | Harga bahan dari supplier | F-02 | `docs/img/bawaan/06_uc02_harga_supplier.png` |
| P-13 | Daftar takaran menu | F-03 | `docs/img/bawaan/07_uc03_daftar_takaran.png` |
| P-14 | Formulir takaran (BoM kit) | F-03 | `docs/img/bawaan/08_uc03_form_takaran_kit.png` |
| P-15 | Hitung stok: formulir terisi, selisih > 2% | F-04 | `docs/img/F04-01-hitung-telur-ditandai.png` |
| P-16 | Hitung stok: selisih > 10% menunggu | F-04, F-14 | `docs/img/F04-02-hitung-es-batu-menunggu.png` |
| P-17 | Daftar hitung stok (tampilan Penanggung Jawab Stok, tanpa selisih) | F-04 | `docs/img/F04-03-daftar-hitung-penanggung-jawab.png` |
| P-18 | Formulir penerimaan barang | F-05 | `docs/img/bawaan/18_uc05_form_penerimaan.png` |
| P-19 | Konfirmasi *backorder* | F-05 | `docs/img/bawaan/19_uc05_konfirmasi_backorder.png` |
| P-20 | Penerimaan selesai | F-05 | `docs/img/bawaan/20_uc05_penerimaan_selesai.png` |
| P-21 | Impor penjualan: berkas dipilih | F-06 | `docs/img/F06-01-impor-20-11-draf.png` |
| P-22 | Impor penjualan: berhasil | F-06 | `docs/img/F06-01-impor-20-11-berhasil.png` |
| P-23 | Impor ulang tanggal sama ditolak | F-06 | `docs/img/F06-02-impor-ulang-ditolak.png` |
| P-24 | Impor dengan menu tidak dikenal ditolak | F-06 | `docs/img/F06-03-impor-galat-ditolak.png` |
| P-25 | Riwayat impor penjualan | F-06 | `docs/img/F06-04-riwayat-impor.png` |
| P-26 | Pemakaian bahan teoretis | F-07 | `docs/img/F07-01-pemakaian-teoretis.png` |
| P-27 | Laporan selisih stok | F-08 | `docs/img/F08-01-laporan-selisih.png` |
| P-28 | Laporan stok bawaan | F-08 | `docs/img/bawaan/26_uc08_laporan_stok.png` |
| P-29 | Batas stok (*replenishment*) | F-09 | `docs/img/bawaan/09_uc09_batas_stok_replenishment.png` |
| P-30 | Daftar draf pesanan pembelian | F-09 | `docs/img/bawaan/10_uc09_daftar_draf_pesanan.png` |
| P-31 | Draf pesanan pembelian | F-09 | `docs/img/bawaan/11_uc09_draf_pesanan_pembelian.png` |
| P-32 | Pesanan pembelian terkonfirmasi | F-10 | `docs/img/bawaan/12_uc10_pesanan_terkonfirmasi.png` |
| P-33 | Dokumen pesanan PDF | F-10 | `docs/img/bawaan/13_uc10_dokumen_pesanan_pdf.png` |
| P-34 | Dasbor persediaan | F-11 | `docs/img/bawaan/27_uc11_dasbor_persediaan.png` |
| P-35 | Dasbor pembelian | F-11 | `docs/img/bawaan/28_uc11_dasbor_pembelian.png` |
| P-36 | Penjualan per menu (pivot) | F-11 | `docs/img/F11-01-penjualan-per-menu-pivot.png` |
| P-37 | Penjualan per menu (grafik) | F-11 | `docs/img/F11-02-penjualan-per-menu-grafik.png` |
| P-38 | Rekap bulanan (daftar) | F-12 | `docs/img/F12-01-rekap-bulanan.png` |
| P-39 | Rekap bulanan (pivot) | F-12 | `docs/img/F12-02-rekap-pivot.png` |
| P-40 | Persetujuan penyesuaian: daftar menunggu | F-14 | `docs/img/F14-01-daftar-menunggu.png` |
| P-41 | Persetujuan penyesuaian: detail | F-14 | `docs/img/F14-02-detail-penyesuaian.png` |
| P-42 | Persetujuan penyesuaian: disetujui | F-14 | `docs/img/F14-03-disetujui.png` |

Catatan: gambar bawaan memakai data uji M4 (misalnya pesanan P00001), sedangkan gambar custom memakai basis data bersih hasil `scripts/siapkan_database.sh`. Kalau layar bawaan perlu dibuat ulang dengan data yang sama, ikuti langkah di README bagian "Cara Menjalankan Sistem" lalu ambil tangkapan layar secara manual.
