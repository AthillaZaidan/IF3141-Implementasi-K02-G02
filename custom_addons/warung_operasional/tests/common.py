import base64

from odoo.tests.common import TransactionCase
from odoo.tools.misc import file_open


class DasarWarung(TransactionCase):
    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.kasir = cls.env.ref("warung_insinyur.user_kasir")
        cls.pj_stok = cls.env.ref("warung_insinyur.user_pj_stok")
        cls.supervisor = cls.env.ref("warung_insinyur.user_supervisor")
        cls.head_store = cls.env.ref("warung_insinyur.user_head_store")
        cls.owner = cls.env.ref("warung_insinyur.user_owner")
        cls.lokasi_kitchen = cls.env.ref("warung_insinyur.loc_kitchen")

    def bahan(self, xmlid):
        return self.env.ref(f"warung_insinyur.{xmlid}").product_variant_id

    def stok(self, xmlid, lokasi=None):
        lokasi = lokasi or self.lokasi_kitchen
        return self.bahan(xmlid).with_context(location=lokasi.id).qty_available

    def impor_dari_teks(self, teks, nama="uji.csv", pengguna=None):
        pengguna = pengguna or self.kasir
        impor = self.env["wi.impor.penjualan"].with_user(pengguna).create(
            {"nama_berkas": nama, "berkas": base64.b64encode(teks.encode("utf-8"))}
        )
        impor.action_impor()
        return impor

    def impor_dari_sampel(self, nama, pengguna=None):
        with file_open(f"warung_operasional/sample/{nama}", "rb") as berkas:
            teks = berkas.read().decode("utf-8")
        return self.impor_dari_teks(teks, nama, pengguna)
