from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class LoginPage:
    URL = "https://www.saucedemo.com/"

    # Localizadores de la pagina
    _USUARIO = (By.ID, "user-name")
    _CLAVE = (By.ID, "password")
    _BOTON_LOGIN = (By.ID, "login-button")
    _MENSAJE_ERROR = (By.CSS_SELECTOR, "[data-test='error']")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def abrir(self):
        """Abre la pagina de inicio de sesion."""
        self.driver.get(self.URL)

    def iniciar_sesion(self, usuario, clave):
        """Completa las credenciales y realiza el login."""

        self.wait.until(
            EC.visibility_of_element_located(self._USUARIO)
        ).send_keys(usuario)

        self.driver.find_element(*self._CLAVE).send_keys(clave)

        self.wait.until(
            EC.element_to_be_clickable(self._BOTON_LOGIN)
        ).click()

    def obtener_mensaje_error(self):
        """Devuelve el mensaje de error del login."""

        return self.wait.until(
            EC.visibility_of_element_located(self._MENSAJE_ERROR)
        ).text
