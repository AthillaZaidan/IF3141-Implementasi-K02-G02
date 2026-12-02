from odoo.tests import tagged

from .common import DasarWarung

PEMAKAIAN_HARAPAN = {
    "bhn_indomie_goreng": 18,
    "bhn_telur": 21,
    "bhn_kornet": 0.3,
    "bhn_indomie_kuah": 6,
    "bhn_beras": 0.75,
    "bhn_minyak": 0.1,
    "bhn_bawang_merah": 0.05,
    "bhn_kerupuk": 12,
    "bhn_cincau": 0.4,
    "bhn_gula_aren": 0.12,
    "bhn_santan": 0.2,
    "bhn_es_batu": 0.6,
}


@tagged("post_install", "-at_install")
class TestImporPenjualan(DasarWarung):
    def test_impor_berhasil_menyimpan_enam_menu(self):
        impor = self.impor_dari_sampel("penjualan_2026-11-20.csv")
        self.assertEqual(impor.status, "berhasil")
        self.assertEqual(str(impor.tanggal_operasional), "2026-11-20")
        self.assertEqual(len(impor.detail_ids), 6)
        self.assertEqual(impor.jumlah_baris_berhasil, 6)
        self.assertEqual(impor.jumlah_baris_galat, 0)
        self.assertEqual(impor.total_nilai, 502000)
        self.assertEqual(impor.picking_id.state, "done")

    def test_pemakaian_teoretis_sama_dengan_hitungan_manual(self):
        impor = self.impor_dari_sampel("penjualan_2026-11-20.csv")
        pemakaian = {p.bahan_id: p.jumlah for p in impor.pemakaian_ids}
        self.assertEqual(len(pemakaian), len(PEMAKAIAN_HARAPAN))
        for xmlid, jumlah in PEMAKAIAN_HARAPAN.items():
            self.assertAlmostEqual(pemakaian[self.bahan(xmlid)], jumlah, places=4, msg=xmlid)

    def test_stok_berkurang_sebesar_pemakaian_di_lokasi_bahan(self):
        sebelum = {xmlid: self.bahan(xmlid).qty_available for xmlid in PEMAKAIAN_HARAPAN}
        self.impor_dari_sampel("penjualan_2026-11-20.csv")
        for xmlid, jumlah in PEMAKAIAN_HARAPAN.items():
            self.assertAlmostEqual(
                self.bahan(xmlid).qty_available, sebelum[xmlid] - jumlah, places=4, msg=xmlid
            )
        self.assertAlmostEqual(self.stok("bhn_telur"), 60 - 21, places=4)
        self.assertAlmostEqual(self.stok("bhn_beras", self.env.ref("warung_insinyur.loc_gudang")), 10 - 0.75, places=4)
        self.assertAlmostEqual(self.stok("bhn_cincau", self.env.ref("warung_insinyur.loc_bar")), 3 - 0.4, places=4)

    def test_impor_ulang_tanggal_sama_ditolak_dan_tidak_menggandakan(self):
        self.impor_dari_sampel("penjualan_2026-11-20.csv")
        telur = self.stok("bhn_telur")
        kedua = self.impor_dari_sampel("penjualan_2026-11-20.csv")
        self.assertEqual(kedua.status, "ditolak")
        self.assertIn("20-11-2026", kedua.pesan_galat)
        self.assertFalse(kedua.detail_ids)
        self.assertFalse(kedua.picking_id)
        self.assertEqual(self.stok("bhn_telur"), telur)
        berhasil = self.env["wi.impor.penjualan"].search_count(
            [("status", "=", "berhasil"), ("tanggal_operasional", "=", "2026-11-20")]
        )
        self.assertEqual(berhasil, 1)

    def test_menu_tidak_dikenal_menolak_seluruh_berkas(self):
        telur = self.stok("bhn_telur")
        impor = self.impor_dari_sampel("penjualan_2026-11-21_galat.csv")
        self.assertEqual(impor.status, "ditolak")
        self.assertIn("Mie Ayam", impor.pesan_galat)
        self.assertIn("Baris 3", impor.pesan_galat)
        self.assertFalse(impor.detail_ids)
        self.assertFalse(impor.picking_id)
        self.assertEqual(self.stok("bhn_telur"), telur)

    def test_berkas_tanpa_kolom_wajib_ditolak(self):
        impor = self.impor_dari_teks("tanggal,menu\n2026-11-22,Nasi Goreng\n")
        self.assertEqual(impor.status, "ditolak")
        self.assertIn("nama_menu", impor.pesan_galat)
        self.assertIn("jumlah", impor.pesan_galat)

    def test_jumlah_tanggal_dan_waktu_tidak_valid_dilaporkan_per_baris(self):
        impor = self.impor_dari_teks(
            "tanggal,waktu,nama_menu,jumlah\n"
            "2026-11-22,12:00,Nasi Goreng,abc\n"
            "22-11-2026,12:00,Nasi Goreng,2\n"
            "2026-11-22,25:99,Nasi Goreng,2\n"
            "2026-11-22,12:00,Nasi Goreng,-1\n"
        )
        self.assertEqual(impor.status, "ditolak")
        self.assertEqual(impor.jumlah_baris_galat, 4)
        for nomor in ("Baris 2", "Baris 3", "Baris 4", "Baris 5"):
            self.assertIn(nomor, impor.pesan_galat)

    def test_berkas_dengan_dua_tanggal_ditolak(self):
        impor = self.impor_dari_teks(
            "tanggal,nama_menu,jumlah\n2026-11-22,Nasi Goreng,1\n2026-11-23,Nasi Goreng,1\n"
        )
        self.assertEqual(impor.status, "ditolak")
        self.assertIn("Baris 3", impor.pesan_galat)

    def test_berkas_kosong_ditolak(self):
        impor = self.impor_dari_teks("tanggal,nama_menu,jumlah\n")
        self.assertEqual(impor.status, "ditolak")

    def test_berkas_ditolak_boleh_diperbaiki_lalu_diimpor_ulang(self):
        salah = self.impor_dari_teks("tanggal,nama_menu,jumlah\n2026-11-22,Mie Ayam,1\n")
        self.assertEqual(salah.status, "ditolak")
        benar = self.impor_dari_teks("tanggal,nama_menu,jumlah\n2026-11-22,Nasi Goreng,1\n")
        self.assertEqual(benar.status, "berhasil")

    def test_penjualan_melebihi_stok_tetap_tercatat_di_lokasi_bahan(self):
        impor = self.impor_dari_teks("tanggal,nama_menu,jumlah\n2026-11-22,Indomie Goreng Telur Kornet,100\n")
        self.assertEqual(impor.status, "berhasil")
        self.assertAlmostEqual(self.stok("bhn_kornet"), 0.8 - 3, places=4)
        gudang = self.env.ref("stock.stock_location_stock")
        self.assertAlmostEqual(self.bahan("bhn_kornet").with_context(location=gudang.id).qty_available, 0.8 - 3, places=4)

    def test_waktu_transaksi_disimpan_dalam_utc_dan_jam_wib(self):
        impor = self.impor_dari_sampel("penjualan_2026-11-20.csv")
        detail = impor.detail_ids.filtered(lambda d: d.menu_id.name == "Nasi Goreng")
        self.assertEqual(detail.jam_transaksi, 18)
        self.assertEqual(detail.waktu_transaksi.strftime("%Y-%m-%d %H:%M"), "2026-11-20 11:30")
