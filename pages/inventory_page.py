from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class InventoryPage:

    _PRODUCTOS = (By.CSS_SELECTOR, ".inventory_item")
    _NOMBRE = (By.CSS_SELECTOR, ".inventory_item_name")
    _PRECIO = (By.CSS_SELECTOR, ".inventory_item_price")
    _BOTON_AGREGAR_MOCHILA = (By.ID, "add-to-cart-sauce-labs-backpack")
    _CARRITO = (By.CSS_SELECTOR, ".shopping_cart_link")
    _CONTADOR_CARRITO = (By.CSS_SELECTOR, ".shopping_cart_badge")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def obtener_productos(self):
        elementos = self.wait.until(
            EC.visibility_of_all_elements_located(self._PRODUCTOS)
        )

        productos = []

        for elemento in elementos:
            nombre = elemento.find_element(*self._NOMBRE).text
            precio = elemento.find_element(*self._PRECIO).text

            productos.append({
                "nombre": nombre,
                "precio": precio
            })

        return productos

    def agregar_mochila(self):
        self.wait.until(
            EC.element_to_be_clickable(self._BOTON_AGREGAR_MOCHILA)
        ).click()

        self.wait.until(
            EC.visibility_of_element_located(self._CONTADOR_CARRITO)
        )

    def abrir_carrito(self):
        self.wait.until(
            EC.element_to_be_clickable(self._CARRITO)
        ).click()

        self.wait.until(
            EC.url_contains("cart.html"),
            "No se pudo acceder a la pagina del carrito"
        )