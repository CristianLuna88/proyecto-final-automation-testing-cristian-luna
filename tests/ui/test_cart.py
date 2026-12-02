import pytest

from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage
from utils.data_loader import cargar_datos


@pytest.mark.ui
def test_agregar_producto_carrito(driver):
    """Verifica que el producto agregado coincida con el del inventario."""

    datos = cargar_datos("usuarios.json")[0]

    login = LoginPage(driver)
    login.abrir()
    login.iniciar_sesion(datos["usuario"], datos["clave"])

    inventario = InventoryPage(driver)
    productos = inventario.obtener_productos()

    # Obtener los datos del producto seleccionado
    producto_esperado = None

    for producto in productos:
        if producto["nombre"] == "Sauce Labs Backpack":
            producto_esperado = producto
            break

    assert producto_esperado is not None

    inventario.agregar_mochila()
    inventario.abrir_carrito()

    carrito = CartPage(driver)
    productos_carrito = carrito.obtener_productos()

    # Validar el contenido del carrito
    assert len(productos_carrito) == 1

    producto_carrito = productos_carrito[0]

    assert producto_carrito["nombre"] == producto_esperado["nombre"]
    assert producto_carrito["precio"] == producto_esperado["precio"]
    assert producto_carrito["cantidad"] == "1"
