from odoo.exceptions import AccessError, UserError, ValidationError
from odoo.tests import tagged

from .common import DasarWarung


@tagged("post_install", "-at_install")
class TestHitungStok(DasarWarung):
    def hitung(self, fisik, pengguna=None, catatan=False, xmlid="bhn_telur"):
        pengguna = pengguna or self.pj_stok
        return self.env["wi.hitung.stok"].with_user(pengguna).create(
            {
                "bahan_id": self.bahan(xmlid).id,
                "lokasi_id": self.lokasi_kitchen.id,
                "jumlah_fisik": fisik,
                "catatan": catatan,
            }
        )

    def test_selisih_di_bawah_2_persen_diterapkan_tanpa_tanda(self):
        hitung = self.hitung(59)
        data = hitung.sudo()
        self.assertEqual(hitung.status, "diperbarui")
        self.assertFalse(data.ditandai)
        self.assertFalse(data.perlu_persetujuan)
        self.assertAlmostEqual(data.persen_selisih, -100 / 60, places=4)
        self.assertEqual(self.stok("bhn_telur"), 59)

    def test_selisih_di_atas_2_persen_ditandai_dan_tetap_diterapkan(self):
        hitung = self.hitung(57)
        data = hitung.sudo()
        self.assertTrue(data.ditandai)
        self.assertFalse(data.perlu_persetujuan)
        self.assertEqual(hitung.status, "diperbarui")
        self.assertEqual(self.stok("bhn_telur"), 57)

    def test_selisih_tepat_2_persen_tidak_ditandai(self):
        hitung = self.hitung(58.8)
        self.assertFalse(hitung.sudo().ditandai)

    def test_selisih_tepat_10_persen_tidak_perlu_persetujuan(self):
        hitung = self.hitung(54)
        self.assertFalse(hitung.sudo().perlu_persetujuan)
        self.assertEqual(hitung.status, "diperbarui")

    def test_selisih_di_atas_10_persen_menunggu_dan_stok_belum_berubah(self):
        hitung = self.hitung(40, catatan="Telur pecah")
        data = hitung.sudo()
        self.assertEqual(hitung.status, "menunggu")
        self.assertTrue(data.perlu_persetujuan)
        self.assertEqual(self.stok("bhn_telur"), 60)
        self.assertEqual(len(data.penyesuaian_ids), 1)
        self.assertEqual(data.penyesuaian_ids.status, "menunggu")
        self.assertEqual(data.penyesuaian_ids.jumlah_koreksi, -20)
        self.assertEqual(data.penyesuaian_ids.alasan, "Telur pecah")

    def test_supervisor_menyetujui_lalu_stok_menjadi_hasil_hitung(self):
        hitung = self.hitung(40)
        penyesuaian = hitung.sudo().penyesuaian_ids
        penyesuaian.with_user(self.supervisor).setujui()
        self.assertEqual(penyesuaian.status, "disetujui")
        self.assertEqual(penyesuaian.disetujui_oleh, self.supervisor)
        self.assertTrue(penyesuaian.waktu_persetujuan)
        self.assertEqual(hitung.status, "diperbarui")
        self.assertEqual(self.stok("bhn_telur"), 40)

    def test_supervisor_menolak_stok_tetap_dan_status_ditolak(self):
        hitung = self.hitung(40)
        penyesuaian = hitung.sudo().penyesuaian_ids
        penyesuaian.with_user(self.supervisor).tolak()
        self.assertEqual(penyesuaian.status, "ditolak")
        self.assertEqual(hitung.status, "ditolak")
        self.assertEqual(self.stok("bhn_telur"), 60)

    def test_penanggung_jawab_stok_tidak_bisa_menyetujui(self):
        penyesuaian = self.hitung(40).sudo().penyesuaian_ids
        with self.assertRaises(AccessError):
            penyesuaian.with_user(self.pj_stok).setujui()
        with self.assertRaises(AccessError):
            penyesuaian.with_user(self.head_store).setujui()
        self.assertEqual(penyesuaian.status, "menunggu")

    def test_penyesuaian_tidak_bisa_diproses_dua_kali(self):
        penyesuaian = self.hitung(40).sudo().penyesuaian_ids
        penyesuaian.with_user(self.supervisor).setujui()
        with self.assertRaises(UserError):
            penyesuaian.with_user(self.supervisor).tolak()

    def test_riwayat_pergerakan_mencatat_pengguna_penghitung(self):
        self.hitung(57)
        gerakan = self.env["stock.move.line"].search(
            [("product_id", "=", self.bahan("bhn_telur").id), ("reference", "ilike", "Hitung stok closing")]
        )
        self.assertEqual(len(gerakan), 1)
        self.assertEqual(gerakan.create_uid, self.pj_stok)

    def test_stok_tercatat_nol_dengan_hasil_hitung_tersisa_ditandai(self):
        hitung = self.hitung(5, xmlid="bhn_kornet")
        self.assertEqual(hitung.sudo().stok_tercatat, 0.8)
        hitung_nol = self.env["wi.hitung.stok"].with_user(self.pj_stok).create(
            {
                "bahan_id": self.bahan("bhn_kornet").id,
                "lokasi_id": self.env.ref("warung_insinyur.loc_bar").id,
                "jumlah_fisik": 2,
            }
        )
        self.assertEqual(hitung_nol.sudo().stok_tercatat, 0)
        self.assertEqual(hitung_nol.sudo().persen_selisih, 100)
        self.assertEqual(hitung_nol.status, "menunggu")

    def test_jumlah_negatif_ditolak(self):
        with self.assertRaises(ValidationError):
            self.hitung(-1)
