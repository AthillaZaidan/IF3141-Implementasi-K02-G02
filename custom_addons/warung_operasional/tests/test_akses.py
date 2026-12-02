from odoo.exceptions import AccessError
from odoo.tests import tagged

from .common import DasarWarung


@tagged("post_install", "-at_install")
class TestAkses(DasarWarung):
    def setUp(self):
        super().setUp()
        self.impor_dari_sampel("penjualan_2026-11-20.csv")
        self.hitung = self.env["wi.hitung.stok"].with_user(self.pj_stok).create(
            {
                "bahan_id": self.bahan("bhn_telur").id,
                "lokasi_id": self.lokasi_kitchen.id,
                "jumlah_fisik": 38,
            }
        )

    def test_pj_stok_tidak_membaca_selisih_dan_stok_tercatat(self):
        data = self.hitung.with_user(self.pj_stok)
        for nama in ("selisih", "stok_tercatat", "persen_selisih", "ditandai"):
            with self.assertRaises(AccessError, msg=nama):
                data.read([nama])
        self.assertEqual(data.read(["jumlah_fisik", "status"])[0]["jumlah_fisik"], 38)

    def test_pj_stok_tidak_mengubah_hasil_hitung(self):
        with self.assertRaises(AccessError):
            self.hitung.with_user(self.pj_stok).write({"jumlah_fisik": 60})

    def test_kasir_tidak_membuka_hitung_stok_laporan_dan_rekap(self):
        for model in ("wi.hitung.stok", "wi.rekap.bulanan", "wi.penyesuaian.stok"):
            with self.assertRaises(AccessError, msg=model):
                self.env[model].with_user(self.kasir).search([])

    def test_pj_stok_tidak_membuka_impor_penjualan_laporan_dan_rekap(self):
        for model in ("wi.impor.penjualan", "wi.detail.penjualan", "wi.rekap.bulanan", "wi.penyesuaian.stok"):
            with self.assertRaises(AccessError, msg=model):
                self.env[model].with_user(self.pj_stok).search([])

    def test_head_store_membaca_laporan_tetapi_tidak_mengubahnya(self):
        data = self.hitung.with_user(self.head_store)
        self.assertEqual(data.read(["selisih"])[0]["selisih"], -1)
        self.assertTrue(self.env["wi.rekap.bulanan"].with_user(self.head_store).search([]))
        with self.assertRaises(AccessError):
            data.write({"jumlah_fisik": 1})
        with self.assertRaises(AccessError):
            self.env["wi.impor.penjualan"].with_user(self.head_store).create({"nama_berkas": "x.csv"})

    def test_owner_membaca_laporan(self):
        self.assertTrue(self.hitung.with_user(self.owner).read(["selisih"]))
        self.assertTrue(self.env["wi.detail.penjualan"].with_user(self.owner).search([]))

    def test_menu_aplikasi_sesuai_peran(self):
        def menu_terlihat(pengguna):
            menu = self.env["ir.ui.menu"].with_user(pengguna).search([("parent_id", "=", False)])
            return self.env.ref("warung_operasional.menu_warung_root") in menu

        for pengguna in (self.kasir, self.pj_stok, self.supervisor, self.owner, self.head_store):
            self.assertTrue(menu_terlihat(pengguna), pengguna.name)

    def test_menu_pelaporan_tidak_terlihat_oleh_kasir_dan_pj_stok(self):
        for pengguna in (self.kasir, self.pj_stok):
            menu = self.env["ir.ui.menu"].with_user(pengguna).search(
                [("id", "=", self.env.ref("warung_operasional.menu_wi_pelaporan").id)]
            )
            self.assertFalse(menu, pengguna.name)
        menu = self.env["ir.ui.menu"].with_user(self.head_store).search(
            [("id", "=", self.env.ref("warung_operasional.menu_wi_pelaporan").id)]
        )
        self.assertTrue(menu)
