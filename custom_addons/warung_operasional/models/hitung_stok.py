from datetime import timedelta

from odoo import _, api, fields, models
from odoo.exceptions import AccessError, UserError, ValidationError

AMBANG_TANDAI = 2.0
AMBANG_PERSETUJUAN = 10.0
SELISIH_WIB = timedelta(hours=7)
BATAS_JAM_HARI_OPERASIONAL = 3
GRUP_PELAPORAN = "warung_insinyur.group_pelaporan_operasional"
GRUP_PENYETUJU = "warung_operasional.group_penyetuju_penyesuaian"


class HitungStok(models.Model):
    _name = "wi.hitung.stok"
    _description = "Hitung Stok Closing"
    _order = "tanggal_operasional desc, id desc"

    def _tanggal_operasional_awal(self):
        lokal = fields.Datetime.now() + SELISIH_WIB
        if lokal.hour < BATAS_JAM_HARI_OPERASIONAL:
            lokal -= timedelta(days=1)
        return lokal.date()

    bahan_id = fields.Many2one(
        "product.product",
        string="Bahan",
        required=True,
        index=True,
        domain=lambda self: [("categ_id", "=", self.env.ref("warung_insinyur.categ_bahan").id)],
    )
    lokasi_id = fields.Many2one(
        "stock.location",
        string="Lokasi",
        required=True,
        domain=lambda self: [
            ("usage", "=", "internal"),
            ("location_id", "=", self.env.ref("stock.stock_location_stock").id),
        ],
    )
    tanggal_operasional = fields.Date(
        string="Tanggal Operasional", required=True, default=_tanggal_operasional_awal, index=True
    )
    waktu_hitung = fields.Datetime(string="Waktu Hitung", default=fields.Datetime.now, readonly=True)
    jumlah_fisik = fields.Float(string="Jumlah Terhitung", required=True, digits="Product Unit of Measure")
    satuan_id = fields.Many2one(related="bahan_id.uom_id", string="Satuan")
    catatan = fields.Char(string="Catatan")
    user_id = fields.Many2one(
        "res.users", string="Dihitung Oleh", default=lambda self: self.env.user, readonly=True
    )
    status = fields.Selection(
        [
            ("diperbarui", "Stok Diperbarui"),
            ("menunggu", "Menunggu Tinjauan Supervisor"),
            ("ditolak", "Ditolak"),
        ],
        string="Status",
        readonly=True,
        index=True,
    )
    stok_tercatat = fields.Float(
        string="Stok Tercatat", readonly=True, digits="Product Unit of Measure", groups=GRUP_PELAPORAN
    )
    selisih = fields.Float(
        string="Selisih", readonly=True, digits="Product Unit of Measure", groups=GRUP_PELAPORAN
    )
    persen_selisih = fields.Float(string="Selisih (%)", readonly=True, groups=GRUP_PELAPORAN)
    ditandai = fields.Boolean(string="Selisih > 2%", readonly=True, index=True, groups=GRUP_PELAPORAN)
    perlu_persetujuan = fields.Boolean(string="Selisih > 10%", readonly=True, groups=GRUP_PELAPORAN)
    penyesuaian_ids = fields.One2many("wi.penyesuaian.stok", "hitung_id", string="Penyesuaian")

    @api.depends("bahan_id", "tanggal_operasional")
    def _compute_display_name(self):
        for hitung in self:
            hitung.display_name = "%s (%s)" % (
                hitung.bahan_id.display_name or "",
                hitung.tanggal_operasional or "",
            )

    @api.constrains("jumlah_fisik")
    def _cek_jumlah_fisik(self):
        for hitung in self:
            if hitung.jumlah_fisik < 0:
                raise ValidationError(_("Jumlah terhitung tidak boleh negatif."))

    @api.model_create_multi
    def create(self, vals_list):
        hitungan = super().create(vals_list)
        for hitung in hitungan:
            hitung.sudo().simpan_hitung()
        return hitungan

    def write(self, vals):
        if not self.env.su and not self.env.user.has_group(GRUP_PENYETUJU):
            raise AccessError(_("Hasil hitung stok tidak dapat diubah setelah disimpan."))
        return super().write(vals)

    def hitung_persen_selisih(self, tercatat, fisik):
        if tercatat:
            return (fisik - tercatat) / tercatat * 100.0
        return 0.0 if not fisik else 100.0

    def simpan_hitung(self):
        self.ensure_one()
        tercatat = self.bahan_id.with_context(location=self.lokasi_id.id).qty_available
        persen = self.hitung_persen_selisih(tercatat, self.jumlah_fisik)
        self.write(
            {
                "stok_tercatat": tercatat,
                "selisih": self.jumlah_fisik - tercatat,
                "persen_selisih": persen,
                "ditandai": abs(persen) > AMBANG_TANDAI,
                "perlu_persetujuan": abs(persen) > AMBANG_PERSETUJUAN,
            }
        )
        self.bandingkan_stok()

    def bandingkan_stok(self):
        self.ensure_one()
        if self.perlu_persetujuan:
            self.write({"status": "menunggu"})
            self.env["wi.penyesuaian.stok"].sudo().ajukan(self)
        else:
            self.terapkan_penyesuaian()

    def terapkan_penyesuaian(self):
        self.ensure_one()
        if self.status == "diperbarui":
            raise UserError(_("Hitung stok ini sudah diterapkan."))
        kuantitas = self.env["stock.quant"].sudo().with_context(inventory_mode=True).create(
            {
                "product_id": self.bahan_id.id,
                "location_id": self.lokasi_id.id,
                "inventory_quantity": self.jumlah_fisik,
            }
        )
        koreksi = kuantitas.inventory_diff_quantity
        if koreksi:
            lokasi_inventaris = self.bahan_id.with_company(kuantitas.company_id).property_stock_inventory
            asal, tujuan = (lokasi_inventaris, kuantitas.location_id) if koreksi > 0 else (kuantitas.location_id, lokasi_inventaris)
            nilai = kuantitas.with_context(
                inventory_name=_("Hitung stok closing %s", self.tanggal_operasional)
            )._get_inventory_move_values(abs(koreksi), asal, tujuan)
            self.env["stock.move"].sudo().with_context(inventory_mode=False).create(nilai)._action_done()
        kuantitas.action_clear_inventory_quantity()
        self.write({"status": "diperbarui"})
