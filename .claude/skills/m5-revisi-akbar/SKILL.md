---
name: m5-revisi-akbar
description: Panduan orang yang mengerjakan Revisi Akbar IF3141 K02-G02 - memeriksa kesinambungan dokumen M1 sampai M5, merevisi M2, M3, M4, menyiapkan Revisi Milestone 4, dan menggabungkan PDF menjadi satu dokumen revisi akbar.
---

# Revisi akbar

Baca `m5-panduan-umum` dulu (aturan, format, nama berkas). Bahan utama: `docs/perubahan-terhadap-m4.md`, daftar selisih antara dokumen lama dan aplikasi yang sebenarnya dibangun. Dokumen M1 sampai M4, TOR, dan Interview ada di Drive tim, **bukan di repositori** (publik, ada perjanjian kerahasiaan).

## Apa yang diminta panduan

Revisi akbar adalah kesempatan memeriksa ulang dan memperbaiki seluruh dokumen. Yang diperiksa:

1. Kesinambungan kondisi umum perusahaan dengan masalah yang dianalisis di M1.
2. Kesesuaian masalah M1 dengan alternatif solusi sampai solusi terpilih di M2.
3. Kesesuaian gambaran umum solusi terpilih dengan analisis kebutuhan sistem di M3.
4. Kesesuaian kebutuhan M3 dengan rancangan sistem di M4 (panduan menulis "Milestone 5", maksudnya rancangan di M4 dan hasilnya di M5).
5. Pembaruan batasan, asumsi, dan lingkup pekerjaan bila perlu.

Hasilnya satu PDF **`IF3141 - RevisiAkbar - K02 - G02.pdf`** yang merupakan gabungan, berurutan:

1. Cover Revisi Akbar (dari template di Drive, diganti sesuai kebutuhan, diunduh PDF)
2. Dokumen Interview
3. Dokumen *Terms of Reference*
4. Milestone 1 yang sudah direvisi
5. Milestone 2 yang sudah direvisi
6. Milestone 3 yang sudah direvisi
7. Milestone 4 yang sudah direvisi
8. Milestone 5

Penggabungan **hanya menyambung PDF tanpa penyesuaian apa pun**: tidak mengubah ukuran halaman, tidak memotong, tidak menambah nomor halaman. Karena itu semua perbaikan harus sudah masuk ke tiap dokumen sebelum digabung.

Terpisah dari itu ada deliverable **`IF3141 - Milestone 4 - K02 - G02 - Revisi.pdf`** (sama dengan M4 yang direvisi).

## Langkah kerja

1. Baca `docs/perubahan-terhadap-m4.md` sampai habis. Itu daftar perubahan yang sudah pasti.
2. Buka M1 sampai M4 dan jalankan daftar periksa di bawah. Catat temuan di satu berkas kerja di Drive (dokumen, bagian, temuan, perbaikan, status).
3. Perbaiki di dokumen sumber (Google Docs atau berkas Word), bukan di PDF. Ikuti aturan format di `m5-panduan-umum`.
4. Sinkronkan angka, nama, dan ID dengan **M3 sebagai acuan**. Jangan mengubah angka (15 karyawan, 2%, 10%, 5 akun, dan seterusnya) tanpa persetujuan semua anggota.
5. Pengunggahan ulang dokumen di Drive: pakai **Kelola versi › Upload versi baru** supaya tautan tim tidak berubah, dan pastikan tidak ada yang sedang menyunting.
6. Ekspor semua dokumen ke PDF, periksa urutan halaman, lalu gabungkan.
7. Cek hasil gabungan: jumlah halaman sama dengan jumlah halaman dokumen satuan, tidak ada halaman kosong, urutan benar.

Hasil revisi tiap dokumen boleh diberi nama `IF3141 - Milestone N - K02 - G02 - Revisi.pdf` untuk arsip. Hanya M4 yang dikumpulkan sebagai berkas terpisah.

## Menggabungkan PDF

Pilih salah satu. Ganti nama berkas sesuai milikmu, urutan harus seperti daftar di atas.

```bash
pdfunite cover.pdf interview.pdf tor.pdf m1.pdf m2.pdf m3.pdf m4.pdf m5.pdf "IF3141 - RevisiAkbar - K02 - G02.pdf"
```

(`pdfunite` ada di paket poppler: `brew install poppler`.) Alternatif:

```bash
qpdf --empty --pages cover.pdf interview.pdf tor.pdf m1.pdf m2.pdf m3.pdf m4.pdf m5.pdf -- "IF3141 - RevisiAkbar - K02 - G02.pdf"
```

Atau dengan Python:

```python
from pypdf import PdfWriter
penulis = PdfWriter()
for berkas in ["cover.pdf", "interview.pdf", "tor.pdf", "m1.pdf", "m2.pdf", "m3.pdf", "m4.pdf", "m5.pdf"]:
    penulis.append(berkas)
penulis.write("IF3141 - RevisiAkbar - K02 - G02.pdf")
```

## Perubahan yang sudah pasti perlu masuk dokumen

Rincian lengkap dan alasan ada di `docs/perubahan-terhadap-m4.md`. Ringkasan per dokumen:

| Dokumen | Yang perlu disesuaikan |
|---|---|
| **M1** | Biasanya tidak berubah. Periksa saja kesinambungan masalah (PB, PR, PE, GP) ke M2 |
| **M2** | Solusi terpilih menyebut *Odoo Online* paket Standard tanpa kustomisasi kode. Implementasi memakai Odoo 17 yang dijalankan sendiri lewat Docker dengan satu modul custom. Sesuaikan deskripsi solusi, pembanding alternatif, biaya dan risiko, tanpa mengubah alasan pemilihan Odoo |
| **M3** | Perbarui batasan, asumsi, dan lingkup (platform, modul custom). Kebutuhan FR, QR, CR, AR, DR tetap. Periksa kalimat yang menyebut "tanpa kustomisasi kode" atau "Odoo Online" |
| **M4 (Revisi)** | I.3 dan I.5: tambahkan entitas baru atau jelaskan (pemakaian teoretis, rekap bulanan). I.7 dan Bab II: layar dan langkah FR-04, FR-06, FR-07, FR-08, FR-12 berubah ke layar *Hitung Stok*, *Impor Penjualan*, *Laporan Selisih Stok*, *Rekap Bulanan*. Cocokkan *Flow of Events* dan *sequence diagram* UC-04, UC-06, UC-07, UC-08, UC-12 dengan perilaku aplikasi |
| **M5** | Dikerjakan tim M5. Pastikan Tabel 1.1 dan 1.2 sama dengan M3 dan M4 |

## Daftar periksa kesinambungan

| # | Periksa | Di mana |
|---|---|---|
| 1 | Setiap masalah yang dianalisis M1 muncul sebagai kesenjangan atau kebutuhan di M2 | M1 → M2 |
| 2 | Solusi terpilih M2 memenuhi RQ-02, RQ-03, RQ-04 (dan mendukung RQ-08) | M2 |
| 3 | Setiap FR M3 punya *use case* di M4 (13 FR ↔ 13 UC), dan setiap UC punya *sequence diagram* dan skenario uji | M3 → M4 |
| 4 | ID konsisten: PB, PR, PE, GP, RQ, FR, QR, CR, AR, DR, IW, IO, OW, UC, A | Semua |
| 5 | Nama aktor sama: Owner, Supervisor, Head Store, Kasir, Penanggung Jawab Stok; DFD memakai "Staf *Kitchen*/*Bar*" sesuai diagram konteks M3 | M3, M4 |
| 6 | Aturan dan angka sama di semua dokumen: selisih > 2% dan > 10%, impor ganda = 0, 5 akun, 3 modul, PO lewat WhatsApp | Semua |
| 7 | Penomoran tabel dan gambar berurutan tanpa bentrok (M4 pernah bentrok di Tabel 1.7 dan 1.8) | M4, M5 |
| 8 | Judul gambar sequence diagram tertulis "*Sequence Diagram*" bukan "*Class Diagram*" | M4 |
| 9 | Format: miring untuk istilah asing, judul tabel dan gambar, font, tidak ada sisa paragraf templat | Semua |
| 10 | Placeholder dan salah ketik yang tersisa | Semua |

## Temuan yang sudah diketahui di TOR

Terbaca dari berkas Word TOR di folder M1 (periksa apakah versi yang dikumpulkan masih sama). TOR tidak masuk daftar "yang sudah direvisi" di panduan, jadi konsultasikan dengan asisten apakah boleh dikoreksi sebelum digabung:

- Bagian perjanjian kerahasiaan masih berisi placeholder: `Tim Peneliti KXX-GYY`, `[tanggal bulan tahun]` (dua kali), dan `[kota]`.
- Tertulis "tahun akademik 2025/2026 semester 2", sedangkan tugas besar ini semester 5 tahun akademik 2026/2027.
- Salah ketik: "Supervisor Operasionaldari dan oleh karena itu" (kurang spasi dan kata).

## Daftar periksa sebelum menyerahkan

- [ ] Semua perubahan di `docs/perubahan-terhadap-m4.md` bagian 1 sampai 3 sudah masuk ke dokumen terkait.
- [ ] Keterbatasan di bagian 4 tercatat jujur di dokumen, tidak diklaim terpenuhi.
- [ ] Daftar periksa kesinambungan terisi semua, temuan sudah ditutup.
- [ ] Daftar isi, daftar gambar, dan daftar tabel di tiap dokumen sudah diperbarui sebelum ekspor.
- [ ] Gabungan PDF berisi 8 bagian dengan urutan benar dan nama berkas sesuai.
- [ ] `IF3141 - Milestone 4 - K02 - G02 - Revisi.pdf` dibuat dari M4 yang sama.
- [ ] Tidak ada dokumen revisi yang diunggah ke repositori publik.
