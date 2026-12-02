import pytest

from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage
from pages.checkout_step_one_page import CheckoutStepOnePage
from pages.checkout_step_two_page import CheckoutStepTwoPage
from pages.checkout_complete_page import CheckoutCompletePage
from utils.data_loader import cargar_datos
from utils.logger import logger


@pytest.mark.ui
def test_checkout_completo(driver):
    """Verifica el flujo completo de una compra."""

    logger.info("Iniciando prueba de checkout completo")

    usuario = cargar_datos("usuarios.json")[0]
    datos_checkout = cargar_datos("checkout.json")

    login = LoginPage(driver)

    logger.info("Abriendo SauceDemo")
    login.abrir()

    logger.info(f"Iniciando sesion con usuario: {usuario['usuario']}")
    login.iniciar_sesion(usuario["usuario"], usuario["clave"])

    inventario = InventoryPage(driver)

    logger.info("Agregando mochila al carrito")
    inventario.agregar_mochila()

    logger.info("Abriendo carrito")
    inventario.abrir_carrito()

    carrito = CartPage(driver)
    productos_carrito = carrito.obtener_productos()

    logger.info(f"Productos encontrados en el carrito: {productos_carrito}")

    assert len(productos_carrito) == 1
    assert productos_carrito[0]["nombre"] == "Sauce Labs Backpack"

    logger.info("Iniciando checkout")
    carrito.iniciar_checkout()

    checkout_uno = CheckoutStepOnePage(driver)

    logger.info("Completando formulario de compra")

    checkout_uno.completar_formulario(
        datos_checkout["nombre"],
        datos_checkout["apellido"],
        datos_checkout["codigo_postal"]
    )

    logger.info("Continuando al resumen de compra")
    checkout_uno.continuar()

    checkout_dos = CheckoutStepTwoPage(driver)
    productos_resumen = checkout_dos.obtener_productos()

    logger.info(f"Productos encontrados en el resumen: {productos_resumen}")

    assert len(productos_resumen) == 1

    logger.info("Validando nombre y precio del producto")

    assert productos_resumen[0]["nombre"] == productos_carrito[0]["nombre"]
    assert productos_resumen[0]["precio"] == productos_carrito[0]["precio"]

    logger.info("Finalizando compra")
    checkout_dos.finalizar_compra()

    checkout_final = CheckoutCompletePage(driver)
    mensaje = checkout_final.obtener_mensaje_confirmacion()

    logger.info(f"Mensaje de confirmacion obtenido: {mensaje}")
    logger.info(f"Mensaje esperado: {datos_checkout['mensaje_esperado']}")

    assert mensaje == datos_checkout["mensaje_esperado"]

    logger.info("Prueba de checkout completada correctamente")
