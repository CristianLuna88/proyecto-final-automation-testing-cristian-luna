import pytest

from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from utils.data_loader import cargar_datos
from utils.logger import logger


@pytest.mark.ui
def test_inventario(driver):
    """Verifica los productos disponibles en el inventario."""

    logger.info("Iniciando prueba de inventario")

    datos = cargar_datos("usuarios.json")[0]

    login = LoginPage(driver)
    login.abrir()

    logger.info(f"Iniciando sesion con usuario: {datos['usuario']}")
    login.iniciar_sesion(datos["usuario"], datos["clave"])

    inventario = InventoryPage(driver)

    logger.info("Obteniendo productos del inventario")
    productos = inventario.obtener_productos()

    logger.info(f"Cantidad de productos encontrados: {len(productos)}")

    # Validar cantidad de productos
    assert len(productos) == 6

    # Validar nombre y precio de cada producto
    for producto in productos:

        logger.info(f"Validando producto: {producto['nombre']} - {producto['precio']}")

        assert producto["nombre"] != ""
        assert producto["precio"].startswith("$")
        assert float(producto["precio"][1:]) > 0

    logger.info("Prueba de inventario completada correctamente")
