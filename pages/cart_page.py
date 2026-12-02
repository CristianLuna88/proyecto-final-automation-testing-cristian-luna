from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class CartPage:

    # Localizadores del carrito
    _PRODUCTOS = (By.CSS_SELECTOR, ".cart_item")
    _NOMBRE = (By.CSS_SELECTOR, ".inventory_item_name")
    _PRECIO = (By.CSS_SELECTOR, ".inventory_item_price")
    _CANTIDAD = (By.CSS_SELECTOR, ".cart_quantity")
    _BOTON_CHECKOUT = (By.ID, "checkout")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def obtener_productos(self):
        """Obtiene los productos agregados al carrito."""

        productos = self.wait.until(
            EC.visibility_of_all_elements_located(self._PRODUCTOS)
        )

        datos_productos = []

        for producto in productos:
            nombre = producto.find_element(*self._NOMBRE).text
            precio = producto.find_element(*self._PRECIO).text
            cantidad = producto.find_element(*self._CANTIDAD).text

            datos_productos.append({
                "nombre": nombre,
                "precio": precio,
                "cantidad": cantidad
            })

        return datos_productos

    def iniciar_checkout(self):
        self.wait.until(
            EC.element_to_be_clickable(self._BOTON_CHECKOUT)
        ).click()

        self.wait.until(
            EC.url_contains("checkout-step-one.html"),
            "No se pudo acceder al formulario de checkout"
        )