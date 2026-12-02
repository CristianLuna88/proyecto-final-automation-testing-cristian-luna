import pytest

from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from utils.data_loader import cargar_datos


@pytest.mark.ui
def test_inventario(driver):
    """Verifica los productos disponibles en el inventario."""

    datos = cargar_datos("usuarios.json")[0]

    login = LoginPage(driver)
    login.abrir()
    login.iniciar_sesion(datos["usuario"], datos["clave"])

    inventario = InventoryPage(driver)
    productos = inventario.obtener_productos()

    # Validar cantidad de productos
    assert len(productos) == 6

    # Validar nombre y precio de cada producto
    for producto in productos:
        assert producto["nombre"] != ""
        assert producto["precio"].startswith("$")
        assert float(producto["precio"][1:]) > 0
