import time
import unittest
from selenium import webdriver
from selenium.common import TimeoutException
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as ec


class PruebaLogin (unittest.TestCase):

    def setUp(self):
        self.driver = webdriver.Chrome()
        self.driver.maximize_window()
        self.driver.get("https://www.saucedemo.com/")

        WebDriverWait(self.driver,10).until(ec.presence_of_element_located((By.XPATH, "//input[contains(@id, 'user-name')]")))
        WebDriverWait(self.driver,10).until(ec.presence_of_element_located((By.XPATH, "//input[contains(@id, 'password')]")))
        WebDriverWait(self.driver,10).until(ec.presence_of_element_located((By.XPATH, "//input[contains(@id, 'login-button')]")))

    def ingresar_datos_usuario_password(self,username="",password=""):
        if username:
            nom = self.driver.find_element(By.XPATH,"//input[contains(@id, 'user-name')]")
            nom.send_keys(username)
        if password:
            pw =self.driver.find_element(By.XPATH,"//input[contains(@id, 'password')]")
            pw.send_keys(password)

        self.driver.find_element(By.XPATH,"//input[contains(@id, 'login-button')]").click()
        time.sleep(3)

    def test_validar_username_y_password_incorrectos_login(self):
        driver =self.driver
        try:
            self.ingresar_datos_usuario_password("Ramon","admin123")

            error = driver.find_element(By.XPATH, "//h3[contains(@data-test, 'error')]")
            error = error.text

            if error == "Epic sadface: Username and password do not match any user in this service":
                print("El error de los datos es correcto")
                print("Prueba 1 OK")
            time.sleep(3)
        except TimeoutException as ex:
            print(ex.msg)
            print("Elemento no encontrado - Prueba 1")

    def test_validar_password_login(self):
        driver =self.driver
        try:
            self.ingresar_datos_usuario_password("","admin123")
            error = driver.find_element(By.XPATH, "//h3[contains(@data-test, 'error')]")
            error = error.text

            if error == "Epic sadface: Username is required":
                print("Falta campo nombre")
                print("Prueba 2 OK")
            time.sleep(3)
        except TimeoutException as ex:
            print(ex.msg)
            print("Elemento no encontrado - Prueba 2")

    def test_validar_username_login(self):
        driver =self.driver
        try:
            self.ingresar_datos_usuario_password("Ramon","")
            error = driver.find_element(By.XPATH, "//h3[contains(@data-test, 'error')]")
            error = error.text

            if error == "Epic sadface: Password is required":
                print("Falta campo Password")
                print("Prueba 3 OK")
            time.sleep(3)
        except TimeoutException as ex:
            print(ex.msg)
            print("Elemento no encontrado - Prueba 3")

    def test_validar_username_password_vacio_login(self):
        driver =self.driver
        try:
            self.ingresar_datos_usuario_password("","")

            error = driver.find_element(By.XPATH, "//h3[contains(@data-test, 'error')]")
            error = error.text

            if error == "Epic sadface: Username is required":
                print("Faltan los dos campos")
                print("Prueba 4 OK")
            time.sleep(3)
        except TimeoutException as ex:
            print(ex.msg)
            print("Elemento no encontrado - Prueba 4")

    def test_validar_username_y_password_correcto_login(self):
        driver =self.driver
        try:
            self.ingresar_datos_usuario_password("standard_user", "secret_sauce")
            WebDriverWait(self.driver, 10).until(ec.presence_of_element_located((By.XPATH, "//div[contains(@class, 'app_logo')]")))
            elemento = driver.find_element(By.XPATH, "//div[contains(@class, 'app_logo')]")
            elemento.is_enabled()

            print("El elemento es: " + str(elemento))
            print("Prueba 5 OK")


            time.sleep(3)
        except TimeoutException as ex:
            print(ex.msg)
            print("Elemento no encontrado - Prueba 5")

    @staticmethod
    def suite():
        suite = unittest.TestSuite()
        suite.addTest(PruebaLogin("test_validar_username_y_password_incorrectos_login"))
        suite.addTest(PruebaLogin("test_validar_password_login"))
        suite.addTest(PruebaLogin("test_validar_username_login"))
        suite.addTest(PruebaLogin("test_validar_username_password_vacio_login"))
        suite.addTest(PruebaLogin("test_validar_username_y_password_correcto_login"))
        return suite

    def tearDown(self):
        self.driver.quit()

if __name__ == "__main__":
    runner = unittest.TextTestRunner()
    runner.run(PruebaLogin.suite())