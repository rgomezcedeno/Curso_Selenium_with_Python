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
        WebDriverWait(self.driver, 10).until(ec.presence_of_element_located((By.XPATH, "//input[contains(@id, 'password')]")))
        WebDriverWait(self.driver, 10).until(ec.presence_of_element_located((By.XPATH, "//input[contains(@id, 'login-button')]")))

    def test_validar_username_y_password_llenos_login(self):
        driver =self.driver
        try:
            nom = driver.find_element(By.XPATH, "//input[contains(@id, 'user-name')]")
            nom.send_keys("Ramon")
            clave = driver.find_element(By.XPATH, "//input[contains(@id, 'password')]")
            clave.send_keys("admin123")
            btn = driver.find_element(By.XPATH, "//input[contains(@id, 'login-button')]")
            btn.click()

            error = driver.find_element(By.XPATH, "//h3[contains(@data-test, 'error')]")
            error = error.text

            if error == "Epic sadface: Username and password do not match any user in this service":
                print("El error de los datos es correcto")
                print("Prueba 1 OK")
            time.sleep(3)
        except TimeoutException as ex:
            print(ex.msg)
            print("Elemento no encontrado")

    def test_validar_password_login(self):
        driver =self.driver
        try:
            clave = driver.find_element(By.XPATH, "//input[contains(@id, 'password')]")
            clave.send_keys("admin123")
            btn = driver.find_element(By.XPATH, "//input[contains(@id, 'login-button')]")
            btn.click()

            error = driver.find_element(By.XPATH, "//h3[contains(@data-test, 'error')]")
            error = error.text

            if error == "Epic sadface: Username is required":
                print("Falta campo nombre")
                print("Prueba 2 OK")
            time.sleep(3)
        except TimeoutException as ex:
            print(ex.msg)
            print("Elemento no encontrado")

    def test_validar_username_login(self):
        driver =self.driver
        try:
            nom = driver.find_element(By.XPATH, "//input[contains(@id, 'user-name')]")
            nom.send_keys("Ramon")
            btn = driver.find_element(By.XPATH, "//input[contains(@id, 'login-button')]")
            btn.click()

            error = driver.find_element(By.XPATH, "//h3[contains(@data-test, 'error')]")
            error = error.text

            if error == "Epic sadface: Password is required":
                print("Falta campo Password")
                print("Prueba 3 OK")
            time.sleep(3)
        except TimeoutException as ex:
            print(ex.msg)
            print("Elemento no encontrado")

    def test_validar_username_password_vacio_login(self):
        driver =self.driver
        try:
            btn = driver.find_element(By.XPATH, "//input[contains(@id, 'login-button')]")
            btn.click()

            error = driver.find_element(By.XPATH, "//h3[contains(@data-test, 'error')]")
            error = error.text

            if error == "Epic sadface: Username is required":
                print("Faltan los dos campos")
                print("Prueba 4 OK")
            time.sleep(3)
        except TimeoutException as ex:
            print(ex.msg)
            print("Elemento no encontrado")

    def test_validar_username_y_password_correcto_login(self):
        driver =self.driver
        try:
            nom = driver.find_element(By.XPATH, "//input[contains(@id, 'user-name')]")
            nom.send_keys("standard_user")
            clave = driver.find_element(By.XPATH, "//input[contains(@id, 'password')]")
            clave.send_keys("secret_sauce")
            btn = driver.find_element(By.XPATH, "//input[contains(@id, 'login-button')]")
            btn.click()

            elemento = driver.find_element(By.XPATH, "//div[contains(@class, 'app_logo')]")
            elemento.is_enabled()

            print("El elemento es: " + str(elemento))
            print("Prueba 5 OK")


            time.sleep(3)
        except TimeoutException as ex:
            print(ex.msg)
            print("Elemento no encontrado")

    def tearDown(self):
        self.driver.quit()