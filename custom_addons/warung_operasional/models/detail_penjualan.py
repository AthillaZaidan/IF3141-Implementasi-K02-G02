from odoo import fields, models


class DetailPenjualan(models.Model):
    _name = "wi.detail.penjualan"
    _description = "Detail Penjualan"
    _order = "tanggal_operasional desc, id"

    impor_id = fields.Many2one(
        "wi.impor.penjualan", string="Impor Penjualan", required=True, ondelete="cascade", index=True
    )
    tanggal_operasional = fields.Date(related="impor_id.tanggal_operasional", store=True, index=True)
    menu_id = fields.Many2one("product.product", string="Menu", required=True, index=True)
    jumlah_terjual = fields.Float(string="Jumlah Terjual", required=True, digits="Product Unit of Measure")
    nilai_penjualan = fields.Float(string="Nilai Penjualan")
    waktu_transaksi = fields.Datetime(string="Waktu Transaksi")
    jam_transaksi = fields.Integer(string="Jam Transaksi", group_operator="min")
