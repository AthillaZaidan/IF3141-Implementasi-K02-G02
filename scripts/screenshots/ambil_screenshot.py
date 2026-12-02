import argparse
from pathlib import Path

from playwright.sync_api import sync_playwright

RAIZ = Path(__file__).resolve().parents[2]
SAMPEL = RAIZ / "custom_addons" / "warung_operasional" / "sample"
AKUN = {
    "owner": ("owner@warunginsinyur.test", "owner12345"),
    "supervisor": ("supervisor@warunginsinyur.test", "supervisor12345"),
    "headstore": ("headstore@warunginsinyur.test", "headstore12345"),
    "kasir": ("kasir@warunginsinyur.test", "kasir12345"),
    "pjstok": ("pjstok@warunginsinyur.test", "pjstok12345"),
}


class Pengambil:
    def __init__(self, browser, basis, db, keluar):
        self.browser = browser
        self.basis = basis
        self.db = db
        self.keluar = Path(keluar)
        self.keluar.mkdir(parents=True, exist_ok=True)
        self.halaman = None

    def masuk(self, peran, foto_login=None):
        if self.halaman:
            self.halaman.context.close()
        konteks = self.browser.new_context(viewport={"width": 1366, "height": 800}, locale="id-ID")
        self.halaman = konteks.new_page()
        self.halaman.goto(f"{self.basis}/web/login?db={self.db}")
        login, sandi = AKUN[peran]
        self.halaman.fill("input[name=login]", login)
        self.halaman.fill("input[name=password]", sandi)
        if foto_login:
            self.foto(foto_login)
        self.halaman.click("button[type=submit]")
        self.halaman.wait_for_selector(".o_main_navbar", timeout=30000)

    def foto(self, nama):
        self.halaman.wait_for_timeout(700)
        self.halaman.screenshot(path=str(self.keluar / f"{nama}.png"))

    def buka_aksi(self, xmlid, tipe="list"):
        self.halaman.goto(f"{self.basis}/web#action={xmlid}&view_type={tipe}")
        self.halaman.wait_for_selector(f".o_{tipe}_view", timeout=30000)

    def buka_menu_aplikasi(self, nama):
        self.halaman.click(".o_navbar_apps_menu button")
        self.halaman.wait_for_selector(".o-dropdown--menu", timeout=10000)
        self.foto(nama)
        self.halaman.keyboard.press("Escape")

    def impor(self, berkas, nama_foto, status):
        self.buka_aksi("warung_operasional.action_wi_impor_penjualan", "form")
        self.halaman.set_input_files("input[type=file]", str(SAMPEL / berkas))
        self.halaman.wait_for_timeout(1200)
        self.foto(f"{nama_foto}-draf")
        self.halaman.click("button[name=action_impor]")
        self.halaman.wait_for_selector(
            f".o_statusbar_status .o_arrow_button_current:has-text('{status}')", timeout=60000
        )
        self.foto(f"{nama_foto}-{status.lower()}")

    def pilih_m2o(self, nama_field, teks):
        kolom = self.halaman.locator(f"div[name={nama_field}] input")
        kolom.click()
        kolom.fill(teks)
        self.halaman.locator(".o-autocomplete--dropdown-item", has_text=teks).first.click()

    def hitung(self, bahan, lokasi, jumlah, tanggal, catatan=None):
        self.buka_aksi("warung_operasional.action_wi_hitung_stok", "form")
        self.halaman.fill("div[name=tanggal_operasional] input", tanggal)
        self.pilih_m2o("bahan_id", bahan)
        self.pilih_m2o("lokasi_id", lokasi)
        self.halaman.fill("div[name=jumlah_fisik] input", jumlah)
        if catatan:
            self.halaman.fill("div[name=catatan] input", catatan)
        self.halaman.keyboard.press("Tab")
        self.halaman.click(".o_form_button_save")
        self.halaman.wait_for_selector(".o_form_saved, .o_form_button_edit, .o_form_readonly", timeout=15000)


def jalankan(basis, db, keluar):
    with sync_playwright() as p:
        browser = p.chromium.launch()
        a = Pengambil(browser, basis, db, keluar)

        a.masuk("kasir", foto_login="F13-01-layar-masuk")
        a.buka_menu_aplikasi("F13-02-aplikasi-kasir")
        a.impor("penjualan_2026-11-20.csv", "F07-01-impor-20-11", "Berhasil")
        a.halaman.get_by_role("tab", name="Pemakaian Bahan Teoretis").click()
        a.foto("F08-01-pemakaian-teoretis")
        a.impor("penjualan_2026-11-20.csv", "F07-02-impor-ulang", "Ditolak")
        a.impor("penjualan_2026-11-21_galat.csv", "F07-03-impor-galat", "Ditolak")
        a.buka_aksi("warung_operasional.action_wi_impor_penjualan")
        a.foto("F07-04-riwayat-impor")

        a.masuk("pjstok")
        a.hitung("Telur", "Kitchen", "38", "20-11-2026", "Telur pecah dua butir")
        a.foto("F05-01-hitung-telur-ditandai")
        a.hitung("Es Batu", "Bar", "2,5", "20-11-2026", "Es mencair")
        a.foto("F05-02-hitung-es-batu-menunggu")
        a.buka_aksi("warung_operasional.action_wi_hitung_stok")
        a.foto("F05-03-daftar-hitung-penanggung-jawab")
        a.buka_menu_aplikasi("F13-03-aplikasi-pjstok")

        a.masuk("headstore")
        a.buka_aksi("warung_operasional.action_wi_laporan_selisih")
        a.halaman.get_by_role("button", name="Hapus semua").click() if a.halaman.locator(".o_facet_remove").count() else None
        a.foto("F09-01-laporan-selisih")
        a.buka_menu_aplikasi("F13-04-aplikasi-headstore")

        a.masuk("supervisor")
        a.buka_aksi("warung_operasional.action_wi_penyesuaian_stok")
        a.foto("F14-01-daftar-menunggu")
        a.halaman.locator(".o_data_row").first.click()
        a.halaman.wait_for_selector(".o_form_view")
        a.foto("F14-02-detail-penyesuaian")
        a.halaman.click("button[name=setujui]")
        a.halaman.wait_for_selector(".o_statusbar_status .o_arrow_button_current:has-text('Disetujui')", timeout=30000)
        a.foto("F14-03-disetujui")

        a.buka_aksi("warung_operasional.action_wi_rekap_bulanan")
        a.foto("F13-05-rekap-bulanan")
        a.halaman.locator(".o_switch_view.o_pivot").click()
        a.halaman.wait_for_selector(".o_pivot_view")
        a.foto("F13-06-rekap-pivot")

        a.masuk("owner")
        a.buka_aksi("warung_operasional.action_wi_penjualan_menu", "pivot")
        a.foto("F12-01-penjualan-per-menu-pivot")
        a.halaman.locator(".o_switch_view.o_graph").click()
        a.halaman.wait_for_selector(".o_graph_view")
        a.foto("F12-02-penjualan-per-menu-grafik")
        browser.close()


if __name__ == "__main__":
    pengurai = argparse.ArgumentParser()
    pengurai.add_argument("--basis", default="http://localhost:8069")
    pengurai.add_argument("--db", default="odoo_app")
    pengurai.add_argument("--keluar", default=str(RAIZ / "docs" / "img"))
    argumen = pengurai.parse_args()
    jalankan(argumen.basis, argumen.db, argumen.keluar)
