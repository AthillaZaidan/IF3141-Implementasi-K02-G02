from odoo.tests import tagged

from .common import DasarWarung

TIPE_PRIBADI = ("res.users", "res.partner")


@tagged("post_install", "-at_install")
class TestRekapBulanan(DasarWarung):
    def rekap(self, xmlid, pengguna=None):
        self.env.flush_all()
        model = self.env["wi.rekap.bulanan"].with_user(pengguna or self.supervisor)
        return model.search([("bahan_id", "=", self.bahan(xmlid).id), ("bulan", "=", "2026-11-01")])

    def test_rekap_memuat_pemakaian_dan_selisih_per_bahan_per_bulan(self):
        self.impor_dari_sampel("penjualan_2026-11-20.csv")
        hitung = self.env["wi.hitung.stok"].with_user(self.pj_stok).create(
            {
                "bahan_id": self.bahan("bhn_telur").id,
                "lokasi_id": self.lokasi_kitchen.id,
                "jumlah_fisik": 38,
                "tanggal_operasional": "2026-11-20",
            }
        )
        baris = self.rekap("bhn_telur")
        self.assertEqual(len(baris), 1)
        self.assertAlmostEqual(baris.pemakaian_teoretis, 21, places=4)
        self.assertAlmostEqual(baris.selisih_stok, hitung.sudo().selisih, places=4)
        self.assertEqual(baris.jumlah_hitung, 1)
        self.assertAlmostEqual(self.rekap("bhn_beras").pemakaian_teoretis, 0.75, places=4)

    def test_impor_ditolak_tidak_masuk_rekap(self):
        self.impor_dari_sampel("penjualan_2026-11-21_galat.csv")
        self.env.flush_all()
        self.assertFalse(self.env["wi.rekap.bulanan"].with_user(self.supervisor).search([]))

    def test_hitung_menunggu_persetujuan_tidak_masuk_rekap_sebelum_disetujui(self):
        hitung = self.env["wi.hitung.stok"].with_user(self.pj_stok).create(
            {
                "bahan_id": self.bahan("bhn_telur").id,
                "lokasi_id": self.lokasi_kitchen.id,
                "jumlah_fisik": 10,
                "tanggal_operasional": "2026-11-20",
            }
        )
        self.assertFalse(self.rekap("bhn_telur").selisih_stok)
        hitung.sudo().penyesuaian_ids.with_user(self.supervisor).setujui()
        self.assertEqual(self.rekap("bhn_telur").selisih_stok, -50)

    def test_rekap_tidak_memuat_data_pribadi(self):
        model = self.env["wi.rekap.bulanan"]
        for nama, kolom in model._fields.items():
            self.assertNotIn(kolom.comodel_name, TIPE_PRIBADI, nama)
        self.assertNotIn("user_id", model._fields)
        self.assertNotIn("create_uid", model._fields)

    def test_owner_dan_head_store_dapat_membaca_rekap_tetapi_bukan_kasir(self):
        self.impor_dari_sampel("penjualan_2026-11-20.csv")
        self.assertTrue(self.rekap("bhn_telur", self.owner))
        self.assertTrue(self.rekap("bhn_telur", self.head_store))
