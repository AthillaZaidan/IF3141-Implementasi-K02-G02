import base64
import csv
import io
from collections import defaultdict
from datetime import datetime, time, timedelta

from odoo import _, api, fields, models
from odoo.exceptions import UserError

SELISIH_WIB = timedelta(hours=7)
KOLOM_WAJIB = ("tanggal", "nama_menu", "jumlah")
FORMAT_TANGGAL_TAMPIL = "%d-%m-%Y"
JAM_TUTUP_UTC = time(16, 0)


class ImporPenjualan(models.Model):
    _name = "wi.impor.penjualan"
    _description = "Impor Penjualan"
    _order = "tanggal_operasional desc, id desc"
    _rec_name = "nama_berkas"

    nama_berkas = fields.Char(string="Nama Berkas")
    berkas = fields.Binary(string="Berkas CSV", attachment=True)
    tanggal_operasional = fields.Date(string="Tanggal Operasional", readonly=True, index=True)
    waktu_unggah = fields.Datetime(string="Waktu Unggah", default=fields.Datetime.now, readonly=True)
    status = fields.Selection(
        [("draf", "Draf"), ("berhasil", "Berhasil"), ("ditolak", "Ditolak")],
        string="Status",
        default="draf",
        required=True,
        readonly=True,
        index=True,
    )
    jumlah_baris_berhasil = fields.Integer(string="Baris Berhasil", readonly=True)
    jumlah_baris_galat = fields.Integer(string="Baris Galat", readonly=True)
    pesan_galat = fields.Text(string="Pesan Galat", readonly=True)
    user_id = fields.Many2one(
        "res.users", string="Diunggah Oleh", default=lambda self: self.env.user, readonly=True
    )
    detail_ids = fields.One2many("wi.detail.penjualan", "impor_id", string="Detail Penjualan")
    pemakaian_ids = fields.One2many("wi.pemakaian.teoretis", "impor_id", string="Pemakaian Teoretis")
    picking_id = fields.Many2one("stock.picking", string="Dokumen Pengiriman", readonly=True)
    total_nilai = fields.Float(string="Total Penjualan", compute="_compute_total_nilai", store=True)

    def init(self):
        self.env.cr.execute(
            "CREATE UNIQUE INDEX IF NOT EXISTS wi_impor_penjualan_tanggal_berhasil_uniq "
            "ON wi_impor_penjualan (tanggal_operasional) WHERE status = 'berhasil'"
        )

    @api.depends("detail_ids.nilai_penjualan")
    def _compute_total_nilai(self):
        for impor in self:
            impor.total_nilai = sum(impor.detail_ids.mapped("nilai_penjualan"))

    def _peta_menu(self):
        kategori_menu = self.env.ref("warung_insinyur.categ_menu")
        menu = self.env["product.product"].sudo().search([("categ_id", "=", kategori_menu.id)])
        return {produk.name.strip().lower(): produk for produk in menu}

    def _baca_csv(self):
        try:
            teks = base64.b64decode(self.berkas).decode("utf-8-sig")
        except (ValueError, UnicodeDecodeError):
            return None, None
        pembaca = csv.DictReader(io.StringIO(teks))
        try:
            baris = list(pembaca)
        except csv.Error:
            return None, None
        kolom = [(nama or "").strip().lower() for nama in (pembaca.fieldnames or [])]
        return kolom, baris

    def cek_tanggal_duplikat(self, tanggal):
        return bool(
            self.sudo().search_count(
                [("status", "=", "berhasil"), ("tanggal_operasional", "=", tanggal), ("id", "!=", self.id)]
            )
        )

    def validasi_berkas(self):
        self.ensure_one()
        kolom, baris_mentah = self._baca_csv()
        if kolom is None:
            return {"tanggal": None, "baris": [], "galat": [_("Berkas tidak dapat dibaca sebagai CSV UTF-8.")]}
        hilang = [nama for nama in KOLOM_WAJIB if nama not in kolom]
        if hilang:
            return {
                "tanggal": None,
                "baris": [],
                "galat": [_("Templat tidak sesuai. Kolom wajib yang tidak ada: %s.", ", ".join(hilang))],
            }
        peta_menu = self._peta_menu()
        galat = []
        baris = []
        tanggal = None
        for nomor, mentah in enumerate(baris_mentah, start=2):
            data = {(k or "").strip().lower(): (v or "").strip() for k, v in mentah.items()}
            if not any(data.values()):
                continue
            hasil, galat_baris = self._validasi_baris(nomor, data, peta_menu, tanggal)
            galat.extend(galat_baris)
            if hasil:
                tanggal = tanggal or hasil["tanggal"]
                baris.append(hasil)
        if not baris and not galat:
            galat.append(_("Berkas tidak berisi baris penjualan."))
        if tanggal and self.cek_tanggal_duplikat(tanggal):
            galat.append(
                _("Penjualan tanggal %s sudah pernah diimpor.", tanggal.strftime(FORMAT_TANGGAL_TAMPIL))
            )
        return {"tanggal": tanggal, "baris": baris, "galat": galat}

    def _validasi_baris(self, nomor, data, peta_menu, tanggal_acuan):
        galat = []
        try:
            tanggal = datetime.strptime(data.get("tanggal", ""), "%Y-%m-%d").date()
        except ValueError:
            tanggal = None
            galat.append(
                _("Baris %s: tanggal '%s' tidak valid (format YYYY-MM-DD).", nomor, data.get("tanggal", ""))
            )
        if tanggal and tanggal_acuan and tanggal != tanggal_acuan:
            galat.append(_("Baris %s: tanggal berbeda dari baris pertama.", nomor))
        nama_menu = data.get("nama_menu", "")
        menu = peta_menu.get(nama_menu.lower())
        if not menu:
            galat.append(_("Baris %s: nama menu '%s' tidak ditemukan.", nomor, nama_menu))
        jumlah = self._ke_angka(data.get("jumlah", ""))
        if jumlah is None or jumlah <= 0:
            galat.append(_("Baris %s: jumlah '%s' harus berupa angka lebih dari 0.", nomor, data.get("jumlah", "")))
        nilai = None
        if data.get("nilai_penjualan"):
            nilai = self._ke_angka(data["nilai_penjualan"])
            if nilai is None or nilai < 0:
                galat.append(
                    _("Baris %s: nilai penjualan '%s' tidak valid.", nomor, data["nilai_penjualan"])
                )
        jam = menit = None
        if data.get("waktu"):
            try:
                waktu = datetime.strptime(data["waktu"], "%H:%M")
                jam, menit = waktu.hour, waktu.minute
            except ValueError:
                galat.append(_("Baris %s: waktu '%s' tidak valid (format HH:MM).", nomor, data["waktu"]))
        if galat:
            return None, galat
        if nilai is None:
            nilai = menu.list_price * jumlah
        return {
            "tanggal": tanggal,
            "menu": menu,
            "jumlah": jumlah,
            "nilai": nilai,
            "jam": jam,
            "menit": menit,
        }, []

    @staticmethod
    def _ke_angka(teks):
        try:
            return float(teks.replace(",", "."))
        except ValueError:
            return None

    def action_impor(self):
        self.ensure_one()
        if self.status != "draf":
            raise UserError(_("Berkas ini sudah diproses."))
        if not self.berkas:
            raise UserError(_("Pilih berkas CSV terlebih dahulu."))
        hasil = self.validasi_berkas()
        if hasil["galat"]:
            self.write(
                {
                    "status": "ditolak",
                    "tanggal_operasional": hasil["tanggal"],
                    "jumlah_baris_galat": len(hasil["galat"]),
                    "jumlah_baris_berhasil": 0,
                    "pesan_galat": "\n".join(hasil["galat"]),
                }
            )
            return True
        self.simpan_penjualan(hasil)
        return True

    def simpan_penjualan(self, hasil):
        self.ensure_one()
        tanggal = hasil["tanggal"]
        detail = []
        for baris in hasil["baris"]:
            waktu = None
            if baris["jam"] is not None:
                waktu = self._ke_utc(tanggal, baris["jam"], baris["menit"])
            detail.append(
                (
                    0,
                    0,
                    {
                        "menu_id": baris["menu"].id,
                        "jumlah_terjual": baris["jumlah"],
                        "nilai_penjualan": baris["nilai"],
                        "waktu_transaksi": waktu,
                        "jam_transaksi": baris["jam"] or 0,
                    },
                )
            )
        self.write(
            {
                "status": "berhasil",
                "tanggal_operasional": tanggal,
                "jumlah_baris_berhasil": len(hasil["baris"]),
                "jumlah_baris_galat": 0,
                "pesan_galat": False,
                "detail_ids": detail,
            }
        )
        self.hitung_pemakaian_teoretis(tanggal)

    @staticmethod
    def _ke_utc(tanggal, jam, menit):
        return datetime.combine(tanggal, time(jam, menit)) - SELISIH_WIB

    def hitung_pemakaian_teoretis(self, tanggal):
        self.ensure_one()
        agregat = defaultdict(float)
        for detail in self.detail_ids:
            agregat[detail.menu_id] += detail.jumlah_terjual
        pengiriman = self._buat_pengiriman(tanggal, agregat)
        self.picking_id = pengiriman
        pemakaian = defaultdict(float)
        satuan = {}
        for gerakan in pengiriman.move_ids.filtered(lambda g: g.state == "done"):
            pemakaian[gerakan.product_id] += gerakan.quantity
            satuan[gerakan.product_id] = gerakan.product_uom
        self.write(
            {
                "pemakaian_ids": [
                    (0, 0, {"bahan_id": bahan.id, "jumlah": jumlah, "satuan_id": satuan[bahan].id})
                    for bahan, jumlah in pemakaian.items()
                ]
            }
        )

    def _lokasi_utama(self, produk):
        titik = self.env["stock.warehouse.orderpoint"].sudo().search([("product_id", "=", produk.id)], limit=1)
        return titik.location_id or self.env.ref("stock.warehouse0").lot_stock_id

    def _buat_pengiriman(self, tanggal, agregat):
        gudang = self.env.ref("stock.warehouse0").sudo()
        pelanggan = self.env.ref("stock.stock_location_customers")
        waktu_tutup = datetime.combine(tanggal, JAM_TUTUP_UTC)
        pengiriman = self.env["stock.picking"].sudo().create(
            {
                "picking_type_id": gudang.out_type_id.id,
                "location_id": gudang.lot_stock_id.id,
                "location_dest_id": pelanggan.id,
                "origin": _("Penjualan POS %s", tanggal.strftime(FORMAT_TANGGAL_TAMPIL)),
                "scheduled_date": waktu_tutup,
                "move_ids": [
                    (
                        0,
                        0,
                        {
                            "name": menu.display_name,
                            "product_id": menu.id,
                            "product_uom_qty": jumlah,
                            "product_uom": menu.uom_id.id,
                            "location_id": gudang.lot_stock_id.id,
                            "location_dest_id": pelanggan.id,
                        },
                    )
                    for menu, jumlah in agregat.items()
                ],
            }
        )
        pengiriman.action_confirm()
        pengiriman.action_assign()
        for gerakan in pengiriman.move_ids:
            kurang = gerakan.product_uom_qty - gerakan.quantity
            if kurang > 0:
                self.env["stock.move.line"].sudo().create(
                    {
                        "move_id": gerakan.id,
                        "picking_id": pengiriman.id,
                        "product_id": gerakan.product_id.id,
                        "product_uom_id": gerakan.product_uom.id,
                        "location_id": self._lokasi_utama(gerakan.product_id).id,
                        "location_dest_id": gerakan.location_dest_id.id,
                        "quantity": kurang,
                    }
                )
        pengiriman.move_ids.picked = True
        hasil = pengiriman.with_context(skip_backorder=True, skip_sms=True).button_validate()
        if isinstance(hasil, dict):
            raise UserError(_("Dokumen pengiriman penjualan tidak dapat divalidasi otomatis."))
        pengiriman.move_ids.write({"date": waktu_tutup})
        pengiriman.move_ids.move_line_ids.write({"date": waktu_tutup})
        pengiriman.write({"date_done": waktu_tutup})
        return pengiriman
