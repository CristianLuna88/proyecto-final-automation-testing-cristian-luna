import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options


@pytest.fixture(scope="function")
def driver():
    """Configura el navegador para cada prueba de UI."""

    options = Options()
    options.add_argument("--start-maximized")

    navegador = webdriver.Chrome(options=options)

    yield navegador

    navegador.quit()
