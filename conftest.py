import pytest
import pytest_html
import base64

from datetime import datetime
from pathlib import Path
from selenium import webdriver
from selenium.webdriver.chrome.options import Options

from utils.logger import logger


@pytest.fixture(scope="function")
def driver():
    """Configura el navegador para cada prueba de UI."""

    options = Options()
    options.add_argument("--start-maximized")

    # Evitar alertas de contrasenas durante las pruebas
    preferencias = {
        "credentials_enable_service": False,
        "profile.password_manager_enabled": False,
        "profile.password_manager_leak_detection": False
    }

    options.add_experimental_option("prefs", preferencias)

    navegador = webdriver.Chrome(options=options)

    yield navegador

    navegador.quit()

@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """Registra fallos y captura la pantalla en pruebas UI."""

    resultado = yield
    reporte = resultado.get_result()

    # Registrar los fallos de las pruebas
    if reporte.failed:

        logger.error(f"Prueba fallida: {item.name}")
        logger.error(f"Fase del fallo: {reporte.when}")
        logger.error(f"Detalle del error: {reporte.longrepr}")

        # Capturar la pantalla durante la ejecucion
        if reporte.when == "call":

            navegador = item.funcargs.get("driver")

            if navegador is not None:
                logger.info(f"URL al momento del fallo: {navegador.current_url}")

                try:
                    ruta_capturas = (
                        Path(__file__).resolve().parent
                        / "reports"
                        / "screenshots"
                    )

                    ruta_capturas.mkdir(parents=True, exist_ok=True)

                    fecha_hora = datetime.now().strftime(
                        "%Y-%m-%d_%H-%M-%S_%f"
                    )

                    nombre_archivo = f"{item.name}_{fecha_hora}.png"

                    ruta_archivo = ruta_capturas / nombre_archivo

                    # Obtener y guardar la captura
                    captura = navegador.get_screenshot_as_png()
                    ruta_archivo.write_bytes(captura)

                    logger.info(f"Captura guardada: {ruta_archivo}")

                    # Adjuntar la captura al reporte HTML
                    imagen = base64.b64encode(captura).decode("ascii")

                    extras = getattr(reporte, "extras", [])

                    extras.append(
                        pytest_html.extras.png(
                            imagen,
                            name="Captura del fallo"
                        )
                    )

                    reporte.extras = extras

                except Exception as error:
                    logger.error(f"No se pudo generar la captura: {error}")
