class RegistroPage:

    def __init__(self, page):

        self.page = page

        self.input_nombre = page.locator("#nombre")
        self.input_email = page.locator("#email")
        self.input_password = page.locator("#password")
        self.btn_registrar = page.locator("#btn-registrar")
        self.estado = page.locator("#status-box")

    def registrar_usuario(self, nombre, email, password):

        self.input_nombre.fill(nombre)
        self.input_email.fill(email)
        self.input_password.fill(password)

        self.btn_registrar.click()