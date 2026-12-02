from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class CheckoutCompletePage:

    # Localizador del mensaje de confirmacion
    _MENSAJE_CONFIRMACION = (By.CSS_SELECTOR, ".complete-header")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def obtener_mensaje_confirmacion(self):
        """Obtiene el mensaje de confirmacion del pedido."""

        return self.wait.until(
            EC.visibility_of_element_located(self._MENSAJE_CONFIRMACION)
        ).text
