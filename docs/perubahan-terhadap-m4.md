# Perubahan Implementasi terhadap Milestone 1 sampai 4

Dokumen kerja untuk orang yang mengerjakan **Revisi Akbar** dan **Revisi Milestone 4**. Isinya selisih antara apa yang tertulis di dokumen lama dan apa yang sebenarnya dibangun di repositori ini. Tiap butir menyebut bagian dokumen yang perlu disesuaikan.

Aturan yang tetap berlaku: dokumen M1 sampai M4 adalah sumber kebenaran untuk angka, nama, dan ID. Selisih di bawah ini sengaja dicatat satu per satu, jangan diubah diam-diam di dokumen.

## 1. Platform dan pendekatan pengembangan

| Dokumen lama | Implementasi sekarang | Bagian yang perlu disesuaikan |
|---|---|---|
| Odoo Online paket Standard | Odoo 17 Community yang dijalankan sendiri lewat Docker dan PostgreSQL 16 (wajib menurut panduan M5) | M2 (alternatif solusi, biaya, skor), M3 (batasan, asumsi, lingkup), M4 (I.7 dan Bab II menyebut Odoo Online) |
| Tanpa kustomisasi kode | Satu modul custom dari nol, `warung_operasional`, di atas modul konfigurasi `warung_insinyur` | M2 dan M3 (kalimat "tanpa kustomisasi kode"), M4 I.3 dan I.5 |
| Basis data tidak dibangun sendiri, memakai model bawaan Odoo | Tetap memakai model bawaan untuk bahan, supplier, takaran, pesanan, dan stok. Enam model baru ditambahkan (lihat bagian 3) | M4 I.3 (paragraf penjelasan ERD) |

Aturan pengembangan menurut panduan M5: modul `warung_insinyur` termasuk kategori *Pre-Installed Module* dan konfigurasi, sedangkan `warung_operasional` termasuk *Custom Add-Ons From Scratch*.

## 2. Fungsi yang berubah cara kerjanya

Angka dan aturan bisnis M3 tidak berubah. Yang berubah adalah layar dan langkahnya.

### FR-04 Mencatat hasil hitung stok saat closing (UC-04)
- **M4 Bab II.1.4:** penanggung jawab stok mengisi jumlah terhitung di Inventaris Fisik bawaan, lalu Supervisor menekan Terapkan.
- **Sekarang:** layar khusus *Hitung Stok*. Penanggung jawab stok hanya memasukkan jumlah fisik (hitung buta, tidak melihat stok tercatat dan selisih).
  - Selisih sampai 10%: stok langsung diperbarui, sama dengan STD M4 (cabang "selisih ≤ 10%").
  - Selisih lebih dari 10%: status *Menunggu Tinjauan Supervisor*, stok belum berubah, Supervisor menyetujui atau menolak di layar *Persetujuan Penyesuaian* (fitur F-14).
- **Perlu diubah:** langkah dan hasil di M4 II.1.4 dan layar di I.7. Flow of Events dan *sequence diagram* UC-04 belum dicocokkan dengan perilaku baru, periksa ulang.

### FR-06 Mengimpor penjualan harian (UC-06)
- **M4 Bab II.1.6:** *Impor record* bawaan pada dokumen pengiriman, berkas dengan kolom `id`, `picking_type_id/id`, dan seterusnya. Penolakan tanggal ganda lewat kolom *External ID*.
- **Sekarang:** layar khusus *Impor Penjualan*. Berkas CSV UTF-8 dengan kolom `tanggal` (YYYY-MM-DD), `waktu` (HH:MM, opsional), `nama_menu`, `jumlah`, `nilai_penjualan` (opsional). Contoh: `custom_addons/warung_operasional/sample/`.
  - Impor ditolak seluruhnya bila ada galat (templat, tanggal, nama menu, jumlah, waktu, atau tanggal sudah pernah diimpor). Tidak ada data penjualan tersimpan, tetapi percobaan dicatat dengan status *Ditolak* dan pesan galat per baris.
  - Keunikan tanggal dijaga oleh indeks unik di basis data untuk impor berstatus *Berhasil*.
- **Perlu diubah:** M4 II.1.6, dan catatan di `context-milestone-4.md` bagian 4 tentang *External ID*. Hasil yang diharapkan (6 menu, impor ulang ditolak, "Mie Ayam" tidak ditemukan, tidak ada data tersimpan) tetap sama.

### FR-07 Menghitung pemakaian bahan teoretis (UC-07)
- **M4 Bab II.1.7:** pengguna menekan *Tandai sebagai Todo* lalu *Validasi* pada dokumen pengiriman.
- **Sekarang:** otomatis saat impor berhasil. Sistem membuat dan memvalidasi dokumen pengiriman, bahan terurai dari BoM kit, stok berkurang dari lokasi bahan, dan pemakaian dicatat per impor. Angka pemakaian sama dengan tabel M4: Mi Instan Indomie Goreng 18, Telur Ayam 21, Kornet Sapi 0,3 kg, Mi Instan Indomie Kuah Soto 6, Beras 0,75 kg, Minyak Goreng 0,1 L, Bawang Merah 0,05 kg, Kerupuk Jadul Mentah 12, Cincau Hijau 0,4 kg, Gula Aren Cair 0,12 L, Santan 0,2 L, Es Batu 0,6 kg.
- **Perlu diubah:** langkah di M4 II.1.7. Hubungan *include* UC-06 ke UC-07 di M4 sesuai dengan perilaku ini.

### FR-08 Laporan selisih stok (UC-08)
- **M4 Bab II.1.8:** kolom selisih pada Inventaris Fisik.
- **Sekarang:** *Laporan Selisih Stok* dengan stok tercatat, jumlah terhitung, selisih, persentase, penanda > 2% (baris kuning) dan > 10% (baris merah), *filter*, dan pivot. Hanya Owner, Supervisor, dan Head Store yang dapat membukanya.
- **Perlu diubah:** M4 II.1.8 dan layar I.7.

### FR-11 Dasbor operasional (UC-11)
- Dasbor bawaan tidak berubah. Ditambahkan pivot dan grafik *Penjualan per Menu* (dengan jam transaksi) dan *Pemakaian Bahan*.

### FR-12 Mengekspor rekap bulanan (UC-12)
- **M4 Bab II.1.12:** ekspor dari Analisis Pergerakan.
- **Sekarang:** *Rekap Bulanan* per bulan dan bahan: pemakaian teoretis, penerimaan barang, selisih stok, dan jumlah hitung. Dapat diekspor ke Excel (hak ekspor hanya Owner dan Supervisor) dan dicetak ke PDF. Tidak memuat kolom pengguna atau kontak (QR-3, CR-2).
- **Perlu diubah:** M4 II.1.12 dan layar I.7.

### FR-13 Akun dan hak akses (UC-13)
- Lima akun dan matriks peran tetap. Ditambahkan tiga grup: *Impor Penjualan* (Kasir, Supervisor), *Hitung Stok* (Penanggung Jawab Stok, Supervisor), *Penyetuju Penyesuaian Stok* (Supervisor). Grup *Pelaporan Operasional* (Owner, Supervisor, Head Store) sudah ada dari `warung_insinyur`.

## 3. Pemetaan kelas M4 ke implementasi

Kelas yang diimplementasikan sebagai model custom:

| Kelas M4 (I.5) | Model Odoo | Catatan |
|---|---|---|
| `ImporPenjualan` | `wi.impor.penjualan` | `unggahBerkas()` menjadi `action_impor()`, `validasiBerkas()` menjadi `validasi_berkas()`, `cekTanggalDuplikat()` menjadi `cek_tanggal_duplikat()`, `hitungPemakaianTeoretis()` menjadi `hitung_pemakaian_teoretis()`. Ada juga `simpan_penjualan()` |
| `DetailPenjualan` | `wi.detail.penjualan` | Menambah `jam_transaksi` untuk dasbor penjualan per jam |
| `HitungStok` | `wi.hitung.stok` | `simpanHitung()`, `bandingkanStok()`, `hitungPersenSelisih()` menjadi `simpan_hitung()`, `bandingkan_stok()`, `hitung_persen_selisih()`. Ada juga `terapkan_penyesuaian()` |
| `PenyesuaianStok` | `wi.penyesuaian.stok` | `ajukan()`, `setujui()`, `tolak()` |

Entitas baru yang belum ada di 18 kelas M4: `wi.pemakaian.teoretis` (hasil FR-07 per impor dan bahan) dan `wi.rekap.bulanan` (tampilan SQL untuk FR-12). Pertimbangkan menambahkannya ke I.3 dan I.5 pada revisi M4, atau menyebutnya sebagai pengembangan di M5.

Kelas M4 lain dipetakan ke model bawaan Odoo:

| Kelas M4 | Model Odoo |
|---|---|
| `Pengguna` | `res.users` |
| `LokasiPenyimpanan` | `stock.location` |
| `Bahan`, `Menu` | `product.product` (kategori Bahan Baku dan Menu) |
| `Supplier`, `HargaBahanSupplier` | `res.partner`, `product.supplierinfo` |
| `TakaranMenu` | `mrp.bom` dan `mrp.bom.line` jenis kit |
| `AturanStok` | `stock.warehouse.orderpoint` |
| `PergerakanStok` | `stock.move` dan `stock.move.line` |
| `KejadianStokHabis` | belum diimplementasikan (tidak ada di lingkup fungsi F-01 sampai F-14) |
| `PesananPembelian`, `DetailPesanan` | `purchase.order`, `purchase.order.line` |
| `PenerimaanBarang`, `DetailPenerimaan` | `stock.picking` (masuk), `stock.move` |

## 4. Hal yang belum dipenuhi atau perlu diverifikasi

Catat apa adanya di Milestone 5 (bagian kesimpulan dan saran) dan di revisi dokumen, jangan diklaim terpenuhi.

- **Persetujuan pada hari yang sama (QR-1, OW-09):** aplikasi menahan penyesuaian > 10% sampai Supervisor memutuskan, tetapi tidak memaksa batas hari yang sama.
- **Stok tercatat saat hitung:** nilai dikunci saat hitung disimpan. Bila persetujuan baru diberikan setelah ada penjualan lain, stok disetel ke jumlah terhitung, bukan ditambah selisih.
- **Autentikasi dua faktor Owner dan Supervisor (QR-2):** belum dikonfigurasi di modul. Odoo menyediakannya di Preferensi pengguna, perlu dicek dan diaktifkan manual.
- **Kejadian bahan habis (`KejadianStokHabis`, DF 2.1):** tidak ada layar khusus.
- **Kinerja (QR-8, QR-9):** impor satu hari pada data uji selesai dalam hitungan detik, tetapi belum diukur dengan data sebesar operasional dan belum diuji pada jaringan 10 Mbps.
- **Uji paralel 14 hari (OW-11):** di luar lingkup prototipe, tetap rencana operasional.
- **Basis data lama:** database `odoo_app` yang dibuat saat M4 tidak memuat modul baru. Pakai `scripts/siapkan_database.sh` untuk membuat ulang.
