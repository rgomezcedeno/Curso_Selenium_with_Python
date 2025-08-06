from Funciones.Funciones import FuncionesGobles


class PaginaLogin:

    def __init__(self,driver):
        self.driver = driver

    def login_master(self, url, nombre, psw,t):
        driver = self.driver
        f = FuncionesGobles(driver)
        f.navegar(url,t)
        f.texto_xpath_mejorada("//input[contains(@id, 'user-name')]", nombre,t)
        f.texto_xpath_mejorada("//input[contains(@id, 'password')]", psw, t)
        f.click_boton_xpath("//input[contains(@id, 'login-button')]",t)

