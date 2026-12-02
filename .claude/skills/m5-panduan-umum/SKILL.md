---
name: m5-panduan-umum
description: Gambaran proyek Warung Insinyur (IF3141 K02-G02), pembagian kerja Milestone 5, aturan format dokumen, nama berkas deliverable, dan cara menjalankan aplikasi. Muat ini lebih dulu sebelum mengerjakan bagian Milestone 5 atau revisi akbar apa pun.
---

# Panduan umum Milestone 5

Baca ini dulu. Skill peran (`m5-dokumen-1-fitur`, `m5-dokumen-2-penggunaan`, `m5-dokumen-3-pemetaan`, `m5-demo-dan-slide`, `m5-revisi-akbar`) mengandalkan isinya. Semua langkah di sini bisa dikerjakan manual tanpa Claude Code.

## Proyek dalam satu paragraf

Kelompok G02 kelas K02 (IF3141 Sistem Informasi) membangun **Sistem Pengelolaan Stok dan Pelaporan Operasional Terintegrasi Berbasis Odoo** untuk Warung Insinyur, Bandung. Aplikasi sudah jadi di repositori ini: modul konfigurasi `warung_insinyur` dan modul custom `warung_operasional` (Odoo 17, Docker). Daftar fitur F-01 sampai F-14 beserta pemetaan ke kebutuhan M3 dan *use case* M4 ada di `docs/fitur.md`. Aplikasi tidak perlu ditulis ulang. Tugas M5 adalah mendokumentasikan, mempresentasikan, dan mendemokannya, serta merevisi dokumen M1 sampai M4.

## Pembagian kerja

| Orang | Tugas |
|---|---|
| **Pengembang aplikasi** (Athilla) | Aplikasi, repositori, README, tes. Sudah selesai |
| **Dokumen-1** | Dokumen M5 bab I.1 Fitur (14 narasi) dan Lampiran. Skill `m5-dokumen-1-fitur` |
| **Dokumen-2** | Dokumen M5 bab I.2 Cara Penggunaan (langkah dan gambar 14 fitur). Skill `m5-dokumen-2-penggunaan` |
| **Dokumen-3** | Dokumen M5 bab I.3 sampai I.5 (Tabel 1.1 sampai 1.3) dan perakitan dokumen menjadi PDF. Skill `m5-dokumen-3-pemetaan` |
| **Demo-dan-Slide** | Salindia presentasi, video demo, video presentasi, penggabungan video, unggah YouTube. Skill `m5-demo-dan-slide` |
| **Revisi akbar** | Merevisi M1 sampai M4 dan menggabungkan PDF. Skill `m5-revisi-akbar` |

Pembagian ini usulan. Tukar peran boleh asal semua bagian dan semua deliverable punya satu penanggung jawab. Setiap anggota mengisi Log Activity dan Form Asistensinya sendiri.

Nomor gambar dokumen M5: Dokumen-1 memakai Gambar 1.1 sampai 1.14, Dokumen-2 mulai dari 1.15. Koordinasikan agar tidak bentrok.

## Aturan kerja

1. **Dokumen M1 sampai M4 adalah sumber kebenaran** untuk angka, nama, dan ID (15 karyawan, narasumber Syarif Nur Iman, FR-01..13, UC-01..13, aktor A-01..05). Jangan menyesuaikannya dengan transkrip wawancara. Bila menemukan dokumen yang bertentangan dengan dirinya sendiri, catat dan laporkan ke orang revisi akbar.
2. **Repositori ini publik** dan TOR memuat perjanjian kerahasiaan. Jangan menaruh dokumen M1 sampai M4, transkrip, rekaman wawancara, atau data nyata warung di repositori. Isi repositori hanya data uji.
3. **ID tetap**: F-xx sama dengan UC-xx (F-14 tambahan). Jangan mengganti ID tanpa memberi tahu semua orang.
4. Data pada layar dan video adalah **data uji**. Tulis itu di dokumen.
5. Jangan menulis klaim yang belum diuji. Keterbatasan yang jujur ada di `docs/perubahan-terhadap-m4.md` bagian 4 dan di README bagian Kesimpulan.

## Menjalankan aplikasi

Prasyarat: Docker dan Git. Salin `.env.example` menjadi `.env` dan isi `POSTGRES_PASSWORD`.

```bash
./scripts/siapkan_database.sh
```

Windows: `scripts\siapkan_database.cmd`. Buka http://localhost:8069. Akun uji ada di README bagian Kredensial. Skrip ini **menghapus database lalu membuatnya ulang**, jadi pakai juga untuk mengulang rekaman atau tangkapan layar dari keadaan bersih.

Tangkapan layar fitur custom dibuat ulang otomatis:

```bash
pip install playwright
playwright install chromium
python scripts/screenshots/ambil_screenshot.py --db odoo_app
```

Jalankan hanya pada database yang baru dibuat. Skrip mengimpor data dan menyimpan hasil hitung, jadi menjalankannya dua kali menumpuk data. Hasilnya masuk ke `docs/img/`.

Tes otomatis: lihat README bagian Menjalankan Test (harus `0 failed, 0 error(s) of 37 tests`).

## Aturan format dokumen (mengikuti Milestone 3)

- Font IBM Plex Sans 11 pt di semua bagian. Tidak ada sisa warna templat (paragraf merah, biru, kuning dihapus).
- **Istilah asing dimiringkan** di mana pun, termasuk di tabel: *Owner*, *Head Store*, *Kitchen*, *Finance*, *supplier*, *closing*, *server*, *bin card*, nama modul *Inventory*/*Purchase*/*Manufacturing*, *kit*, *bill of materials*, *stock opname*, *smartphone*, *cloud*, *web*, *spreadsheet*, *form*, *reordering rules*, *use case*, *data store*, *sequence diagram*, *backorder*, *include*/*extend*.
- **Tegak** untuk kata KBBI (Supervisor, Kasir, Bar, Staf, dasbor, draf, templat, peramban) dan nama merek atau produk (Odoo, POS, WhatsApp, Excel, CSV, PDF). Identitas kode seperti `HargaBahanSupplier` juga tegak.
- Judul tabel memakai *Heading 4* rata kiri, judul gambar memakai *Heading 5* rata tengah. Nomor pada judul ditebalkan, judulnya tegak, istilah asing di dalamnya tetap miring. Contoh: **Tabel 1.1** Pemetaan Fitur dengan *Functional Requirements*.
- *Heading 1* sampai *Heading 3* seluruhnya tegak.
- Daftar isi (Heading 1 sampai 3), daftar gambar (Heading 5), dan daftar tabel (Heading 4) memakai fitur Google Docs. Perbarui (ikon refresh) sebelum mengekspor PDF.
- Nomor tabel dan gambar berurutan tanpa duplikat.

## Deliverable Milestone 5 dan nama berkasnya

Semua PDF, K02 dan G02 sudah terisi:

| Deliverable | Nama berkas |
|---|---|
| Dokumen Milestone 5 | `IF3141 - Milestone 5 - K02 - G02.pdf` |
| Dokumen Revisi Akbar | `IF3141 - RevisiAkbar - K02 - G02.pdf` |
| Form Asistensi | `IF3141 - Asistensi X - K02 - G02.pdf` |
| Log Activity | `IF3141 - Log Activity X - K02 - G02.pdf` |
| Revisi Milestone 4 | `IF3141 - Milestone 4 - K02 - G02 - Revisi.pdf` |
| Salindia presentasi | `IF3141 - Presentasi Hasil Implementasi Sistem Informasi - K02 - G02.pdf` |
| Video presentasi dan demo | tautan YouTube, judul `IF3141 || Demo Implementasi Hasil Sistem Informasi || Kelompok 02 Kelas 02` |
| Repositori GitHub | tautan repositori publik |

Hal lain dari panduan asisten: repositori harus publik, asisten kelompok (Catherine dan Kefas, akun `catherinealicia08` dan `hgnhao`) di-*invite* sebagai *collaborator*, dan tautan repositori serta video dikumpulkan lewat formulir tugas besar. Tenggat belum tercatat di berkas manapun, tanyakan ke asisten.
