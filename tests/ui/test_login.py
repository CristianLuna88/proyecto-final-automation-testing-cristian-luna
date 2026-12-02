import pytest
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from pages.login_page import LoginPage
from utils.data_loader import cargar_datos


datos_login = cargar_datos("usuarios.json")


@pytest.mark.ui
@pytest.mark.parametrize(
    "datos",
    datos_login,
    ids=["login_exitoso", "usuario_bloqueado"]
)
def test_login(driver, datos):
    """Verifica el login positivo y negativo."""

    login = LoginPage(driver)
    login.abrir()
    login.iniciar_sesion(datos["usuario"], datos["clave"])

    # Validacion segun el escenario de prueba
    if datos["caso"] == "login_exitoso":
        WebDriverWait(driver, 10).until(
            EC.url_contains(datos["resultado_esperado"])
        )

        assert datos["resultado_esperado"] in driver.current_url

    else:
        assert login.obtener_mensaje_error() == datos["resultado_esperado"]
