import pytest

from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage
from utils.data_loader import cargar_datos
from utils.logger import logger


@pytest.mark.ui
def test_agregar_producto_carrito(driver):
    """Verifica que un producto se agregue correctamente al carrito."""

    logger.info("Iniciando prueba de carrito")

    datos = cargar_datos("usuarios.json")[0]

    login = LoginPage(driver)
    login.abrir()

    logger.info(f"Iniciando sesion con usuario: {datos['usuario']}")
    login.iniciar_sesion(datos["usuario"], datos["clave"])

    inventario = InventoryPage(driver)

    logger.info("Obteniendo productos del inventario")
    productos = inventario.obtener_productos()

    producto_esperado = None

    logger.info("Buscando Sauce Labs Backpack en el inventario")

    for producto in productos:
        if producto["nombre"] == "Sauce Labs Backpack":
            producto_esperado = producto
            break

    assert producto_esperado is not None

    logger.info(f"Producto seleccionado: {producto_esperado}")

    logger.info("Agregando mochila al carrito")
    inventario.agregar_mochila()

    logger.info("Abriendo carrito")
    inventario.abrir_carrito()

    carrito = CartPage(driver)
    productos_carrito = carrito.obtener_productos()

    logger.info(f"Productos encontrados en el carrito: {productos_carrito}")

    assert len(productos_carrito) == 1

    logger.info("Validando nombre, precio y cantidad del producto")

    assert productos_carrito[0]["nombre"] == producto_esperado["nombre"]
    assert productos_carrito[0]["precio"] == producto_esperado["precio"]
    assert productos_carrito[0]["cantidad"] == "1"

    logger.info("Prueba de carrito completada correctamente")
