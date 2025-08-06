import time

from selenium.common import TimeoutException
from selenium.webdriver import ActionChains
from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as ec

class FuncionesGobles:

    def __init__(self,driver):
        self.driver = driver

    @staticmethod
    def saludos():
        print("Bienvenido a Page Object Model")

    @staticmethod
    def tiempo(tiempo):
        time.sleep(tiempo)

    def navegar(self,url,tiempo):
        self.driver.get(url)
        self.driver.maximize_window()
        time.sleep(tiempo)

    def texto_xpath(self,xpath,texto,tiempo):
        val = self.driver.find_element(By.XPATH, xpath)
        val.clear()
        val.send_keys(texto)
        time.sleep(tiempo)

    def texto_mejorada(self,tipo_selector, selector, texto, tiempo):
        try:
            if tipo_selector == "xpath":
                val = WebDriverWait(self.driver, 10).until(ec.visibility_of_element_located((By.XPATH, selector)))
            else:
                val = WebDriverWait(self.driver, 10).until(ec.visibility_of_element_located((By.ID, selector)))
            self.driver.execute_script("arguments[0].scrollIntoView();",val)
            val.clear()
            val.send_keys(texto)
            time.sleep(tiempo)
        except TimeoutException as ex:
            print(ex.msg)
            print("No se encontro el elemento: " + selector)

    def texto_id(self,xpath,texto,tiempo):
        val = self.driver.find_element(By.ID,xpath)
        val.clear()
        val.send_keys(texto)
        time.sleep(tiempo)

    def click_boton_xpath(self, xpath, tiempo):
        try:
            val = WebDriverWait(self.driver,10).until(ec.visibility_of_element_located((By.XPATH, xpath)))
            self.driver.execute_script("arguments[0].scrollIntoView();",val)
            val.click()
            time.sleep(tiempo)
        except TimeoutException as ex:
            print(ex.msg)
            print("No se encontro el elemento: " + xpath)

    def click_boton_id(self, id_element, tiempo):
        try:
            val = WebDriverWait(self.driver, 10).until(ec.visibility_of_element_located((By.ID, id_element)))
            self.driver.execute_script("arguments[0].scrollIntoView();",val)
            val.click()
            time.sleep(tiempo)
        except TimeoutException as ex:
            print(ex.msg)
            print("No se encontro el elemento: " + id_element)

    def click_botton(self, tipo_selector, selector, tiempo):
        try:
            if tipo_selector == "xpath":
                val = WebDriverWait(self.driver, 10).until(ec.visibility_of_element_located((By.XPATH, selector)))
            else:
                val = WebDriverWait(self.driver, 10).until(ec.visibility_of_element_located((By.ID, selector)))
            self.driver.execute_script("arguments[0].scrollIntoView()",val)
            val.click()
            time.sleep(tiempo)
        except TimeoutException as ex:
            print(ex.msg)
            print("No se encotro el elemento: "+ selector)

    def select_elemento_by_xpath(self, xpath, id_texto, tiempo):
        try:
            val = WebDriverWait(self.driver, 10).until(ec.visibility_of_element_located((By.XPATH, xpath)))
            self.driver.execute_script("arguments[0].scrollIntoView()",val)
            val = Select(val)
            val.select_by_index(id_texto)
            time.sleep(tiempo)
        except TimeoutException as ex:
            print(ex.msg)
            print("No se encontro el elemento: " + xpath)

    def select_elemento_by_id(self, id_elemento, id_text, tiempo):
        try:
            val = WebDriverWait(self.driver, 10).until(ec.visibility_of_element_located((By.ID, id_elemento)))
            self.driver.execute_script("arguments[0].scrollIntoView()",val)
            val = Select(val)
            #val.select_by_visible_text(texto) -- puede dar problema por no visualizarse
            val.select_by_index(id_text)
            time.sleep(tiempo)
        except TimeoutException as ex:
            print(ex.msg)
            print("No se encontro el elemento: " + id_elemento)

    def select_elemento_by_tipo(self, tipo_elemento, ident_elemento, tipo_seleccion, dato_seleccion, tiempo):
        try:
            if tipo_elemento == "xpath":
                val = WebDriverWait(self.driver, 10).until(ec.visibility_of_element_located((By.XPATH, ident_elemento)))
            else:
                val = WebDriverWait(self.driver, 10).until(ec.visibility_of_element_located((By.ID, ident_elemento)))

            self.driver.execute_script("arguments[0].scrollIntoView()",val)
            val = Select(val)
            if tipo_seleccion == "text":
                val.select_by_visible_text(dato_seleccion)
            elif tipo_seleccion == "index":
                val.select_by_index(dato_seleccion)
            else:
                val.select_by_value(dato_seleccion)
            time.sleep(tiempo)
        except TimeoutException as ex:
             print(ex.msg)
             print("No se encontro el elemento: " + ident_elemento)

    def upload_file(self,tipo_selector, id_selector, ruta_file, tiempo):
        try:
            if tipo_selector == "xpath":
                val = WebDriverWait(self.driver, 10).until(ec.visibility_of_element_located((By.XPATH, id_selector)))
            else:
                val = WebDriverWait(self.driver, 10).until(ec.visibility_of_element_located((By.ID, id_selector)))

            self.driver.execute_script("arguments[0].scrollIntoView()",val)
            val.send_keys(ruta_file)
            time.sleep(tiempo)
        except TimeoutException as ex:
            print(ex.msg)
            print("No se encontro el elemento: " + id_selector)

    def select_checkbox(self,tipo_selector, id_selector, tiempo):
        try:
            if tipo_selector == "xpath":
                val = WebDriverWait(self.driver, 10).until(ec.visibility_of_element_located((By.XPATH, id_selector)))
            else:
                val = WebDriverWait(self.driver, 10).until(ec.visibility_of_element_located((By.ID, id_selector)))

            val.click()
            time.sleep(tiempo)
        except TimeoutException as ex:
            print(ex.msg)
            print("No se encontro el elemento: " + id_selector)

    def select_checkbox_multiples(self, tipo_selector, tiempo, *args):
        try:
            for num in args:
                if tipo_selector == "xpath":
                    val = WebDriverWait(self.driver, 10).until(ec.visibility_of_element_located((By.XPATH, num)))
                else:
                    val = WebDriverWait(self.driver, 10).until(ec.visibility_of_element_located((By.ID, num)))

                val.click()
                time.sleep(tiempo)
        except TimeoutException as ex:
            for num in args:
                print(ex.msg)
                print("No se encontro el elemento: " + num)

    def existe_elemento(self, tipo_selector, selector, tiempo):
        try:
            if tipo_selector == "xpath":
                val = WebDriverWait(self.driver, 10).until(ec.visibility_of_element_located((By.XPATH, selector)))
            else:
                val =WebDriverWait(self.driver, 10).until(ec.visibility_of_element_located((By.ID, selector)))
            self.driver.execute_script("arguments[0].scrollIntoView()", val)
            print("El elemento {} --> existe".format(selector))
            time.sleep(tiempo)
            return "Existe"
        except TimeoutException as ex:
            print(ex.msg)
            print("No se encontro el Elemento: " + selector)
            return "No existe"

    def encontrar_elemento(self, tipo_selector, selector, tiempo):
        val = ""
        try:
            if tipo_selector == "xpath":
                val = WebDriverWait(self.driver, 10).until(ec.visibility_of_element_located((By.XPATH, selector)))
            else:
                val = WebDriverWait(self.driver, 10).until(ec.visibility_of_element_located((By.ID, selector)))
            self.driver.execute_script("arguments[0].scrollIntoView()", val)
            time.sleep(tiempo)

        except TimeoutException as ex:
            print(ex.msg)
            print("No se encontro el elemento: " + selector)

        return val

    def mouse_double_click(self, tipo_selector, selector, tiempo):
        try:
            val = self.encontrar_elemento(tipo_selector, selector, tiempo)
            #if tipo_selector == "xpath":
            #    val = WebDriverWait(self.driver, 10).until(ec.visibility_of_element_located((By.XPATH, selector)))
            #else:
             #   val = WebDriverWait(self.driver, 10).until(ec.visibility_of_element_located((By.ID, selector)))
            self.driver.execute_script("arguments[0].scrollIntoView()", val)
            time.sleep(tiempo)
            achains = ActionChains(self.driver)
            achains.double_click(val).perform()
            time.sleep(tiempo)

        except TimeoutException as ex:
            print(ex.msg)
            print("No se encontro el elemento: " + selector)