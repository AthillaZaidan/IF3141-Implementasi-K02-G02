from odoo import fields, models


class PemakaianTeoretis(models.Model):
    _name = "wi.pemakaian.teoretis"
    _description = "Pemakaian Bahan Teoretis"
    _order = "tanggal_operasional desc, bahan_id"

    impor_id = fields.Many2one(
        "wi.impor.penjualan", string="Impor Penjualan", required=True, ondelete="cascade", index=True
    )
    tanggal_operasional = fields.Date(related="impor_id.tanggal_operasional", store=True, index=True)
    bahan_id = fields.Many2one("product.product", string="Bahan", required=True, index=True)
    jumlah = fields.Float(string="Jumlah Dipakai", required=True, digits="Product Unit of Measure")
    satuan_id = fields.Many2one("uom.uom", string="Satuan")
