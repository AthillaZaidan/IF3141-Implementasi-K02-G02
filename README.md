# Sistem Pengelolaan Stok dan Pelaporan Operasional Terintegrasi Berbasis Odoo

Implementasi tugas besar IF3141 Sistem Informasi untuk **Warung Insinyur**, Bandung.

| | |
|---|---|
| **Kelompok** | G02 |
| **Kelas** | K02 |
| **Sistem** | Sistem Pengelolaan Stok dan Pelaporan Operasional Terintegrasi Berbasis Odoo |
| **Perusahaan** | Warung Insinyur, Jl. Ir. H. Juanda No. 21, Bandung |
| **Dosen** | Muhammad Romadhon Al-ghazali, S.T., MBA |

| NIM | Nama |
|---|---|
| 13524023 | Jonathan Kris Wicaksono |
| 13524029 | Niko Samuel Simanjuntak |
| 13524065 | Kurt Mikhael Purba |
| 13524068 | Athilla Zaidan Zidna Fann |
| 13524107 | Rava Khoman Tuah Saragih |

## Deskripsi Sistem

Warung Insinyur adalah warung Indomie dengan belasan karyawan. Selama ini stok bahan dicatat di *bin card* dan penjualan dicatat di POS secara terpisah, sehingga pencocokan stok fisik dengan penjualan dilakukan manual setelah warung tutup. Akibatnya selisih stok sulit ditelusuri, pemesanan ulang ke supplier sering terlambat, dan Finance Grup Hotel menerima rekap yang disusun tangan. Sistem ini menggantikan pencatatan manual tersebut: stok bahan, takaran per menu, pesanan pembelian, dan laporan dikelola dalam satu aplikasi Odoo, sementara POS tetap dipakai kasir seperti biasa.

Penjualan harian per menu diekspor dari POS sebagai berkas CSV dan diimpor Kasir ke sistem setiap *closing*. Sistem memvalidasi berkas (templat, nama menu, jumlah, dan tanggal yang belum pernah diimpor), lalu menguraikan setiap menu terjual menjadi bahan sesuai takaran sehingga stok tercatat berkurang secara otomatis. Penanggung Jawab Stok memasukkan hasil hitung fisik; sistem membandingkannya dengan stok tercatat, menandai selisih lebih dari 2%, dan menahan selisih lebih dari 10% sampai Supervisor menyetujuinya. Batas stok minimum dan maksimum menghasilkan draf pesanan pembelian yang dikonfirmasi Supervisor dan dikirim sebagai PDF. Owner, Supervisor, dan Head Store membaca laporan selisih serta dasbor, dan Supervisor mengekspor rekap bulanan untuk Finance Grup Hotel tanpa data pribadi.

Sistem terdiri dari dua modul Odoo 17 di `custom_addons/`:

| Modul | Jenis | Isi |
|---|---|---|
| `warung_insinyur` | Konfigurasi modul bawaan (*pre-installed*) | Perusahaan, lokasi Kitchen/Bar/Gudang, 12 bahan, 6 menu, BoM kit, batas stok, 5 akun, grup pelaporan, saldo awal (data uji) |
| `warung_operasional` | **Modul custom dari nol** | Impor penjualan, pemakaian teoretis, hitung stok, persetujuan penyesuaian, laporan selisih, rekap bulanan, dasbor |

Daftar fitur lengkap, pemetaan ke kebutuhan fungsional M3 dan *use case* M4 ada di [docs/fitur.md](docs/fitur.md).

## Cara Menjalankan Sistem

Prasyarat: Docker (Docker Desktop di Windows atau macOS) dan Git. Port 8069 harus kosong.

### Langkah 1. Ambil kode dan siapkan `.env`

```bash
git clone https://github.com/AthillaZaidan/IF3141-Implementasi-K02-G02.git
cd IF3141-Implementasi-K02-G02
cp .env.example .env
```

Buka `.env`, lalu ganti `POSTGRES_PASSWORD` dengan kata sandi bebas.

### Langkah 2. Buat database dan pasang modul

macOS atau Linux:

```bash
./scripts/siapkan_database.sh
```

Windows (Command Prompt):

```bat
scripts\siapkan_database.cmd
```

Skrip ini menghapus database `odoo_app` bila ada, memasang `warung_operasional` (beserta `warung_insinyur`) dengan bahasa Indonesia, lalu menyalakan Odoo. Proses pertama memakan waktu beberapa menit karena image Docker diunduh. Hasil yang diharapkan di akhir keluaran:

![Hasil langkah 2](docs/img/langkah-2-siapkan-database.png)

### Langkah 3. Periksa layanan berjalan

```bash
docker compose ps
```

Layanan `db` dan `web` harus berstatus `Up`:

![Hasil langkah 3](docs/img/langkah-3-compose-ps.png)

### Langkah 4. Buka aplikasi dan masuk

Buka http://localhost:8069, lalu masuk dengan salah satu akun di bagian [Kredensial](#kredensial-per-peran). Contoh di bawah memakai akun Kasir:

![Layar masuk](docs/img/F13-01-layar-masuk.png)

Setelah masuk, menu aplikasi di pojok kiri atas menampilkan aplikasi yang boleh dibuka peran tersebut. Kasir melihat *Warung Insinyur* dan *Inventaris*:

![Menu aplikasi Kasir](docs/img/F13-02-aplikasi-kasir.png)

### Langkah 5. Impor penjualan harian (peran Kasir)

1. Masuk sebagai Kasir, buka **Warung Insinyur › Impor Penjualan**, lalu klik **Baru**.
2. Pilih berkas `custom_addons/warung_operasional/sample/penjualan_2026-11-20.csv`.

   ![Berkas dipilih](docs/img/F06-01-impor-20-11-draf.png)

3. Klik **Impor**. Status berubah menjadi *Berhasil*, enam menu tersimpan, dan dokumen pengiriman tervalidasi:

   ![Impor berhasil](docs/img/F06-01-impor-20-11-berhasil.png)

4. Buka tab **Pemakaian Bahan Teoretis** untuk melihat bahan yang terpakai sesuai takaran:

   ![Pemakaian teoretis](docs/img/F07-01-pemakaian-teoretis.png)

5. Impor berkas yang sama sekali lagi. Sistem menolaknya:

   ![Impor ulang ditolak](docs/img/F06-02-impor-ulang-ditolak.png)

6. Impor `penjualan_2026-11-21_galat.csv` yang memuat menu "Mie Ayam". Sistem menolak seluruh berkas dan menyebut barisnya:

   ![Menu tidak dikenal](docs/img/F06-03-impor-galat-ditolak.png)

### Langkah 6. Catat hitung stok closing (peran Penanggung Jawab Stok)

1. Masuk sebagai Penanggung Jawab Stok, buka **Warung Insinyur › Hitung Stok**, klik **Baru**.
2. Isi tanggal operasional, bahan, lokasi, dan jumlah terhitung, lalu simpan. Contoh: Telur Ayam di Kitchen, 38.

   ![Hitung stok Telur Ayam](docs/img/F04-01-hitung-telur-ditandai.png)

3. Catat satu lagi dengan selisih lebih dari 10%, misalnya Es Batu di Bar, 2,5 kg. Status menjadi *Menunggu Tinjauan Supervisor*:

   ![Hitung stok menunggu](docs/img/F04-02-hitung-es-batu-menunggu.png)

4. Daftar hasil hitung untuk peran ini tidak menampilkan stok tercatat dan selisih:

   ![Daftar hitung](docs/img/F04-03-daftar-hitung-penanggung-jawab.png)

### Langkah 7. Lihat laporan selisih (peran Head Store)

Masuk sebagai Head Store, buka **Warung Insinyur › Pelaporan › Laporan Selisih Stok**. Baris kuning berselisih lebih dari 2%, baris merah lebih dari 10%:

![Laporan selisih](docs/img/F08-01-laporan-selisih.png)

### Langkah 8. Setujui penyesuaian stok (peran Supervisor)

1. Masuk sebagai Supervisor, buka **Warung Insinyur › Persetujuan Penyesuaian**.

   ![Daftar menunggu](docs/img/F14-01-daftar-menunggu.png)

2. Buka baris yang menunggu, periksa data, lalu klik **Setujui dan Terapkan** (atau **Tolak**).

   ![Detail penyesuaian](docs/img/F14-02-detail-penyesuaian.png)

3. Setelah disetujui, stok bahan menjadi jumlah hasil hitung dan status berubah menjadi *Disetujui*:

   ![Disetujui](docs/img/F14-03-disetujui.png)

### Langkah 9. Rekap bulanan (peran Supervisor)

Buka **Warung Insinyur › Pelaporan › Rekap Bulanan**. Pilih baris lalu gunakan **Aksi › Ekspor** untuk Excel atau **Cetak › Rekap Bulanan (PDF)**:

![Rekap bulanan](docs/img/F12-01-rekap-bulanan.png)

### Langkah 10. Dasbor penjualan (peran Owner)

Masuk sebagai Owner, buka **Warung Insinyur › Pelaporan › Penjualan per Menu** (pivot dan grafik), atau aplikasi **Dashboard** untuk dasbor persediaan dan pembelian:

![Penjualan per menu](docs/img/F11-01-penjualan-per-menu-pivot.png)

Fitur bawaan Odoo (data bahan, supplier, takaran, penerimaan barang, batas stok dan draf pesanan, akun) beserta tangkapan layarnya dijelaskan di [docs/fitur.md](docs/fitur.md).

## Kredensial per Peran

Akun ini hanya untuk pengujian lokal. Ganti kata sandi sebelum dipakai di luar pengembangan.

| Peran | Login | Kata sandi | Dapat membuka |
|---|---|---|---|
| Owner | `owner@warunginsinyur.test` | `owner12345` | Laporan selisih, dasbor, rekap bulanan |
| Supervisor | `supervisor@warunginsinyur.test` | `supervisor12345` | Semua fitur, persetujuan, pengaturan akun |
| Head Store | `headstore@warunginsinyur.test` | `headstore12345` | Data bahan, takaran, laporan selisih, dasbor |
| Kasir | `kasir@warunginsinyur.test` | `kasir12345` | Impor penjualan, Inventaris |
| Penanggung Jawab Stok | `pjstok@warunginsinyur.test` | `pjstok12345` | Hitung stok, penerimaan barang |

Administrator Odoo: `admin` / `admin`. Ganti kata sandi ini setelah masuk pertama kali.

## Menjalankan Test

```bash
docker compose run --rm web odoo -d odoo_test --load-language=id_ID -i warung_operasional --test-enable --test-tags /warung_operasional --stop-after-init --without-demo=all
```

Hasil yang diharapkan: `0 failed, 0 error(s) of 37 tests`.

![Hasil test](docs/img/langkah-test-hasil.png)

Untuk menjalankan ulang pada database `odoo_test` yang sama, ganti `-i` dengan `-u`.

## Perintah Berguna

| Keperluan | Perintah |
|---|---|
| Mulai | `docker compose up -d` |
| Lihat log | `docker compose logs -f web` |
| Berhenti (data tetap) | `docker compose down` |
| Berhenti dan **menghapus data** | `docker compose down -v` |
| Setelah mengubah Python | `docker compose restart web` |
| Upgrade modul | `docker compose run --rm web odoo -d odoo_app -u warung_operasional --stop-after-init` |
| Reset database dan pasang ulang | `./scripts/siapkan_database.sh` |
| Ambil ulang screenshot | `python scripts/screenshots/ambil_screenshot.py --db odoo_app` (perlu `pip install playwright` dan `playwright install chromium`) |
| Backup database | `./scripts/export_db.sh` |
| Restore database | `./scripts/import_db.sh` |

Gunakan `docker compose run --rm web odoo ...` (bukan `exec`) karena hanya `run` memasang koneksi database dari `.env`. Perubahan XML dan Python dimuat ulang otomatis (`--dev=reload,xml`), tetapi perubahan model (field baru) memerlukan upgrade modul.

## Struktur Repositori

| Path | Isi |
|---|---|
| `custom_addons/warung_insinyur/` | Konfigurasi dan data uji |
| `custom_addons/warung_operasional/` | Modul custom (model, view, security, report, test, berkas contoh) |
| `docs/fitur.md` | Daftar fitur, aturan bisnis, dan layar |
| `docs/perubahan-terhadap-m4.md` | Selisih implementasi terhadap dokumen M1 sampai M4 |
| `docs/img/` | Tangkapan layar untuk README dan dokumen |
| `scripts/` | Skrip reset database, backup, restore, dan pengambilan screenshot |
| `.claude/skills/` | Panduan pengerjaan Milestone 5 per peran |
| `config/` | Konfigurasi Odoo (pengembangan dan contoh produksi) |

## Kesimpulan dan Saran

Sistem berhasil mengganti pencatatan stok manual dengan alur yang terhubung: penjualan POS yang diimpor langsung mengurangi stok bahan sesuai takaran, hasil hitung fisik dibandingkan otomatis, selisih besar ditahan untuk persetujuan, dan laporan serta rekap bulanan tersedia tanpa penyusunan tangan. Seluruh aturan utama M3 (selisih 2% dan 10%, tolak impor ganda, hak akses per peran, rekap tanpa data pribadi) dicakup oleh 37 test otomatis. Pendekatan memakai fitur bawaan Odoo untuk data induk dan pengadaan, lalu satu modul custom hanya untuk aturan yang tidak tersedia bawaan, menjaga kode tetap kecil dan mudah dirawat.

Keterbatasan yang perlu diperhatikan: batas persetujuan pada hari yang sama belum dipaksa oleh sistem, autentikasi dua faktor untuk Owner dan Supervisor belum dikonfigurasi, kejadian bahan habis belum punya layar khusus, dan kinerja belum diukur dengan data sebesar operasional. Saran pengembangan: ukur kinerja impor dengan data sebulan penuh, aktifkan dan wajibkan autentikasi dua faktor, tambahkan pengingat otomatis untuk persetujuan yang tertunda, lalu lakukan uji paralel 14 hari dengan *bin card* sebelum menghentikan pencatatan manual. Sebelum dipakai di lingkungan operasional, ganti seluruh kata sandi data uji dan terapkan konfigurasi produksi di `config/odoo.prod.conf.example`.
