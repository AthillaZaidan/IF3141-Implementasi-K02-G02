# warung_operasional

Modul custom (*from scratch*) untuk **Sistem Pengelolaan Stok dan Pelaporan Operasional Terintegrasi Berbasis Odoo** (IF3141 K02-G02). Modul ini bergantung pada `warung_insinyur` (konfigurasi dan data uji) dan menambah aturan yang tidak tersedia di Odoo bawaan.

## Model

| Model | Kelas M4 | Fungsi | FR |
|---|---|---|---|
| `wi.impor.penjualan` | `ImporPenjualan` | Mengunggah, memvalidasi, dan menyimpan berkas penjualan harian | FR-06 |
| `wi.detail.penjualan` | `DetailPenjualan` | Baris penjualan per menu dengan jam transaksi | FR-06 |
| `wi.pemakaian.teoretis` | (baru) | Pemakaian bahan teoretis per impor, dari BoM kit | FR-07 |
| `wi.hitung.stok` | `HitungStok` | Hasil hitung stok closing, selisih, penanda > 2% dan > 10% | FR-04, FR-08 |
| `wi.penyesuaian.stok` | `PenyesuaianStok` | Persetujuan Supervisor untuk selisih > 10% | FR-04, FR-08 |
| `wi.rekap.bulanan` | (baru, tampilan SQL) | Rekap bulanan pemakaian, penerimaan, dan selisih stok | FR-12 |

## Aturan yang diimplementasikan

- Berkas penjualan ditolak seluruhnya bila ada galat, dan tanggal yang sudah pernah diimpor ditolak. Keunikan tanggal dijaga indeks unik parsial pada impor berstatus `berhasil`.
- Impor berhasil membuat dan memvalidasi dokumen pengiriman. Menu (BoM kit) terurai menjadi bahan, stok berkurang dari lokasi bahan, dan pemakaian tercatat.
- Hitung stok selisih sampai 10% langsung diterapkan. Selisih lebih dari 10% menunggu keputusan Supervisor. Selisih lebih dari 2% ditandai.
- Penanggung Jawab Stok tidak dapat membaca stok tercatat dan selisih, serta tidak dapat mengubah hasil hitung setelah tersimpan.
- Rekap bulanan tidak memuat kolom pengguna atau kontak.

## Grup akses

| Grup | Anggota |
|---|---|
| Impor Penjualan | Kasir, Supervisor |
| Hitung Stok | Penanggung Jawab Stok, Supervisor |
| Penyetuju Penyesuaian Stok | Supervisor |
| Pelaporan Operasional (dari `warung_insinyur`) | Owner, Supervisor, Head Store |

## Templat berkas impor

CSV UTF-8, satu hari per berkas.

| Kolom | Wajib | Isi |
|---|---|---|
| `tanggal` | ya | `YYYY-MM-DD`, sama di semua baris |
| `nama_menu` | ya | Sama persis dengan nama menu di Odoo |
| `jumlah` | ya | Angka lebih dari 0 |
| `waktu` | tidak | `HH:MM` (WIB) |
| `nilai_penjualan` | tidak | Bila kosong dihitung dari harga jual menu |

Contoh: `sample/penjualan_2026-11-20.csv` (valid) dan `sample/penjualan_2026-11-21_galat.csv` (menu tidak dikenal).

## Install dan test

```bash
./scripts/siapkan_database.sh
docker compose run --rm web odoo -d odoo_test --load-language=id_ID -i warung_operasional --test-enable --test-tags /warung_operasional --stop-after-init --without-demo=all
```

Test memakai tag `post_install` supaya melihat data dan saldo stok dari `warung_insinyur`.
