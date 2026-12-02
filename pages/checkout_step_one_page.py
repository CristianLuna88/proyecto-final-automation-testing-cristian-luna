from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class CheckoutStepOnePage:

    # Localizadores del formulario
    _NOMBRE = (By.ID, "first-name")
    _APELLIDO = (By.ID, "last-name")
    _CODIGO_POSTAL = (By.ID, "postal-code")
    _BOTON_CONTINUAR = (By.ID, "continue")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def completar_formulario(self, nombre, apellido, codigo_postal):
        """Completa los datos del comprador."""

        self.wait.until(
            EC.visibility_of_element_located(self._NOMBRE)
        ).send_keys(nombre)

        self.driver.find_element(*self._APELLIDO).send_keys(apellido)

        self.driver.find_element(*self._CODIGO_POSTAL).send_keys(codigo_postal)

    def continuar(self):
        """Avanza hacia el resumen de la compra."""

        self.wait.until(
            EC.element_to_be_clickable(self._BOTON_CONTINUAR)
        ).click()
