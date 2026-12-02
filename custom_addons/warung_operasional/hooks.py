FORMAT_TANGGAL_CR4 = "%d-%m-%Y"


def post_init_hook(env):
    bahasa = env["res.lang"].with_context(active_test=False).search([("code", "=", "id_ID")])
    bahasa.write({"date_format": FORMAT_TANGGAL_CR4})
