from odoo import fields, models, tools


class RekapBulanan(models.Model):
    _name = "wi.rekap.bulanan"
    _description = "Rekap Bulanan Pemakaian dan Selisih Stok"
    _auto = False
    _order = "bulan desc, bahan_id"

    bulan = fields.Date(string="Bulan", readonly=True)
    bahan_id = fields.Many2one("product.product", string="Bahan", readonly=True)
    kategori_id = fields.Many2one("product.category", string="Kategori", readonly=True)
    satuan_id = fields.Many2one("uom.uom", string="Satuan", readonly=True)
    pemakaian_teoretis = fields.Float(string="Pemakaian Teoretis", readonly=True)
    penerimaan = fields.Float(string="Penerimaan Barang", readonly=True)
    selisih_stok = fields.Float(string="Selisih Stok", readonly=True)
    jumlah_hitung = fields.Integer(string="Jumlah Hitung Stok", readonly=True)

    def init(self):
        tools.drop_view_if_exists(self.env.cr, self._table)
        self.env.cr.execute(
            """
            CREATE VIEW wi_rekap_bulanan AS (
                WITH pemakaian AS (
                    SELECT date_trunc('month', p.tanggal_operasional)::date AS bulan,
                           p.bahan_id,
                           SUM(p.jumlah) AS jumlah
                    FROM wi_pemakaian_teoretis p
                    JOIN wi_impor_penjualan i ON i.id = p.impor_id AND i.status = 'berhasil'
                    GROUP BY 1, 2
                ),
                penerimaan AS (
                    SELECT date_trunc('month', m.date)::date AS bulan,
                           m.product_id AS bahan_id,
                           SUM(m.quantity) AS jumlah
                    FROM stock_move m
                    JOIN stock_picking_type t ON t.id = m.picking_type_id
                    WHERE t.code = 'incoming' AND m.state = 'done'
                    GROUP BY 1, 2
                ),
                hitung AS (
                    SELECT date_trunc('month', h.tanggal_operasional)::date AS bulan,
                           h.bahan_id,
                           SUM(h.selisih) AS selisih,
                           COUNT(*) AS jumlah
                    FROM wi_hitung_stok h
                    WHERE h.status = 'diperbarui'
                    GROUP BY 1, 2
                ),
                kunci AS (
                    SELECT bulan, bahan_id FROM pemakaian
                    UNION SELECT bulan, bahan_id FROM penerimaan
                    UNION SELECT bulan, bahan_id FROM hitung
                )
                SELECT row_number() OVER (ORDER BY k.bulan, k.bahan_id) AS id,
                       k.bulan,
                       k.bahan_id,
                       tmpl.categ_id AS kategori_id,
                       tmpl.uom_id AS satuan_id,
                       COALESCE(pm.jumlah, 0) AS pemakaian_teoretis,
                       COALESCE(pn.jumlah, 0) AS penerimaan,
                       COALESCE(h.selisih, 0) AS selisih_stok,
                       COALESCE(h.jumlah, 0) AS jumlah_hitung
                FROM kunci k
                JOIN product_product pp ON pp.id = k.bahan_id
                JOIN product_template tmpl ON tmpl.id = pp.product_tmpl_id
                LEFT JOIN pemakaian pm ON pm.bulan = k.bulan AND pm.bahan_id = k.bahan_id
                LEFT JOIN penerimaan pn ON pn.bulan = k.bulan AND pn.bahan_id = k.bahan_id
                LEFT JOIN hitung h ON h.bulan = k.bulan AND h.bahan_id = k.bahan_id
            )
            """
        )
