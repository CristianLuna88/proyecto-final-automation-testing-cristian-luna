import pytest

from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage
from pages.checkout_step_one_page import CheckoutStepOnePage
from pages.checkout_step_two_page import CheckoutStepTwoPage
from pages.checkout_complete_page import CheckoutCompletePage
from utils.data_loader import cargar_datos


@pytest.mark.ui
def test_checkout_completo(driver):
    """Verifica el flujo completo de compra."""

    usuario = cargar_datos("usuarios.json")[0]
    datos_checkout = cargar_datos("checkout.json")

    # Iniciar sesion
    login = LoginPage(driver)
    login.abrir()
    login.iniciar_sesion(usuario["usuario"], usuario["clave"])

    # Agregar producto y abrir carrito
    inventario = InventoryPage(driver)
    inventario.agregar_mochila()
    inventario.abrir_carrito()

    # Obtener producto del carrito
    carrito = CartPage(driver)
    productos_carrito = carrito.obtener_productos()

    assert len(productos_carrito) == 1
    assert productos_carrito[0]["nombre"] == "Sauce Labs Backpack"

    carrito.iniciar_checkout()

    # Completar datos del comprador
    checkout_uno = CheckoutStepOnePage(driver)

    checkout_uno.completar_formulario(
        datos_checkout["nombre"],
        datos_checkout["apellido"],
        datos_checkout["codigo_postal"]
    )

    checkout_uno.continuar()

    # Validar resumen de compra
    checkout_dos = CheckoutStepTwoPage(driver)
    productos_resumen = checkout_dos.obtener_productos()

    assert len(productos_resumen) == 1
    assert productos_resumen[0]["nombre"] == productos_carrito[0]["nombre"]
    assert productos_resumen[0]["precio"] == productos_carrito[0]["precio"]

    checkout_dos.finalizar_compra()

    # Validar confirmacion del pedido
    checkout_final = CheckoutCompletePage(driver)
    mensaje = checkout_final.obtener_mensaje_confirmacion()

    assert mensaje == datos_checkout["mensaje_esperado"]
