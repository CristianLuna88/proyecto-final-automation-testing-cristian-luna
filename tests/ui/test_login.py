import pytest
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from pages.login_page import LoginPage
from utils.data_loader import cargar_datos
from utils.logger import logger


datos_login = cargar_datos("usuarios.json")


@pytest.mark.ui
@pytest.mark.parametrize(
    "datos",
    datos_login,
    ids=["login_exitoso", "usuario_bloqueado"]
)
def test_login(driver, datos):
    """Verifica el login positivo y negativo."""

    logger.info(f"Iniciando escenario: {datos['caso']}")

    login = LoginPage(driver)

    logger.info("Abriendo SauceDemo")
    login.abrir()

    logger.info(f"Iniciando sesion con usuario: {datos['usuario']}")
    login.iniciar_sesion(datos["usuario"], datos["clave"])

    # Validacion segun el escenario de prueba
    if datos["caso"] == "login_exitoso":

        logger.info("Validando acceso al inventario")

        WebDriverWait(driver, 10).until(
            EC.url_contains(datos["resultado_esperado"])
        )

        assert datos["resultado_esperado"] in driver.current_url

    else:

        logger.info("Validando mensaje de usuario bloqueado")

        mensaje = login.obtener_mensaje_error()

        logger.info(f"Mensaje obtenido: {mensaje}")

        assert mensaje == datos["resultado_esperado"]

    logger.info(f"Escenario completado correctamente: {datos['caso']}")
