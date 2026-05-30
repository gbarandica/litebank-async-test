from playwright.sync_api import Page, expect
from pages.registro_page import RegistroPage
import time


def test_registro_usuario_async(page: Page):

    registro = RegistroPage(page)

    # Abrir frontend
    page.goto("http://localhost:3000")

    # Generar email único
    timestamp = int(time.time())

    email = f"qa{timestamp}@test.com"

    # Registrar usuario
    registro.registrar_usuario(
        "Guillermo QA",
        email,
        "123456"
    )

    # Validación resiliente (Polling inteligente)
    expect(registro.estado).to_contain_text(
        "Usuario Creado Exitosamente",
        timeout=10000
    )