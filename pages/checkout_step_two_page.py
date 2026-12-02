from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class CheckoutStepTwoPage:

    # Localizadores del resumen de compra
    _PRODUCTOS = (By.CSS_SELECTOR, ".cart_item")
    _NOMBRE = (By.CSS_SELECTOR, ".inventory_item_name")
    _PRECIO = (By.CSS_SELECTOR, ".inventory_item_price")
    _BOTON_FINALIZAR = (By.ID, "finish")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def obtener_productos(self):
        """Obtiene los productos del resumen de compra."""

        productos = self.wait.until(
            EC.visibility_of_all_elements_located(self._PRODUCTOS)
        )

        datos_productos = []

        for producto in productos:
            nombre = producto.find_element(*self._NOMBRE).text
            precio = producto.find_element(*self._PRECIO).text

            datos_productos.append({
                "nombre": nombre,
                "precio": precio
            })

        return datos_productos

    def finalizar_compra(self):
        """Confirma y finaliza la compra."""

        self.wait.until(
            EC.element_to_be_clickable(self._BOTON_FINALIZAR)
        ).click()
