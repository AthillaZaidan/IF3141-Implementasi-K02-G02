from odoo import _, api, fields, models
from odoo.exceptions import AccessError, UserError

GRUP_PENYETUJU = "warung_operasional.group_penyetuju_penyesuaian"


class PenyesuaianStok(models.Model):
    _name = "wi.penyesuaian.stok"
    _description = "Penyesuaian Stok"
    _order = "id desc"

    hitung_id = fields.Many2one(
        "wi.hitung.stok", string="Hitung Stok", required=True, ondelete="cascade", index=True
    )
    bahan_id = fields.Many2one(related="hitung_id.bahan_id", string="Bahan", store=True)
    lokasi_id = fields.Many2one(related="hitung_id.lokasi_id", string="Lokasi", store=True)
    tanggal_operasional = fields.Date(related="hitung_id.tanggal_operasional", string="Tanggal Operasional", store=True)
    stok_tercatat = fields.Float(related="hitung_id.stok_tercatat", string="Stok Tercatat")
    jumlah_fisik = fields.Float(related="hitung_id.jumlah_fisik", string="Jumlah Terhitung")
    jumlah_koreksi = fields.Float(string="Jumlah Koreksi", readonly=True, digits="Product Unit of Measure")
    persen_selisih = fields.Float(related="hitung_id.persen_selisih", string="Selisih (%)")
    alasan = fields.Char(related="hitung_id.catatan", string="Alasan dari Penghitung")
    catatan_supervisor = fields.Char(string="Catatan Supervisor")
    status = fields.Selection(
        [("menunggu", "Menunggu"), ("disetujui", "Disetujui"), ("ditolak", "Ditolak")],
        string="Status",
        default="menunggu",
        required=True,
        readonly=True,
        index=True,
    )
    disetujui_oleh = fields.Many2one("res.users", string="Diproses Oleh", readonly=True)
    waktu_persetujuan = fields.Datetime(string="Waktu Persetujuan", readonly=True)

    @api.depends("bahan_id", "tanggal_operasional")
    def _compute_display_name(self):
        for penyesuaian in self:
            penyesuaian.display_name = "%s (%s)" % (
                penyesuaian.bahan_id.display_name or "",
                penyesuaian.tanggal_operasional or "",
            )

    def ajukan(self, hitung):
        return self.create({"hitung_id": hitung.id, "jumlah_koreksi": hitung.selisih})

    def _pastikan_penyetuju(self):
        if not self.env.user.has_group(GRUP_PENYETUJU):
            raise AccessError(_("Hanya Supervisor yang dapat menyetujui atau menolak penyesuaian stok."))
        if any(penyesuaian.status != "menunggu" for penyesuaian in self):
            raise UserError(_("Penyesuaian ini sudah diproses."))

    def setujui(self):
        self._pastikan_penyetuju()
        for penyesuaian in self:
            penyesuaian.hitung_id.sudo().terapkan_penyesuaian()
            penyesuaian.write(
                {
                    "status": "disetujui",
                    "disetujui_oleh": self.env.user.id,
                    "waktu_persetujuan": fields.Datetime.now(),
                }
            )

    def tolak(self):
        self._pastikan_penyetuju()
        for penyesuaian in self:
            penyesuaian.hitung_id.sudo().write({"status": "ditolak"})
            penyesuaian.write(
                {
                    "status": "ditolak",
                    "disetujui_oleh": self.env.user.id,
                    "waktu_persetujuan": fields.Datetime.now(),
                }
            )
