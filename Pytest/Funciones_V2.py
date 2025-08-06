import time

from selenium.common import TimeoutException
from selenium.webdriver import ActionChains, Keys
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

    def texto_mejorada(self,tipo_selector, selector, texto, tiempo):
        try:
            val = self.encontrar_elemento(tipo_selector, selector, tiempo)
            val.clear()
            val.send_keys(texto)
            time.sleep(tiempo)
        except TimeoutException as ex:
            print(ex.msg)
            print("No se encontro el elemento: " + selector)

    def click_botton(self, tipo_selector, selector, tiempo):
        try:
            val = self.encontrar_elemento(tipo_selector, selector, tiempo)
            val.click()
            time.sleep(tiempo)
        except TimeoutException as ex:
            print(ex.msg)
            print("No se encotro el elemento: "+ selector)

    def select_elemento_by_tipo(self, tipo_selector, selector, tipo_seleccion, dato_seleccion, tiempo):
        try:
            val = self.encontrar_elemento(tipo_selector, selector, tiempo)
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
             print("No se encontro el elemento: " + selector)

    def upload_file(self,tipo_selector, selector, ruta_file, tiempo):
        try:
            val = self.encontrar_elemento(tipo_selector, selector, tiempo)
            val.send_keys(ruta_file)
            time.sleep(tiempo)
        except TimeoutException as ex:
            print(ex.msg)
            print("No se encontro el elemento: " + selector)

    def select_checkbox(self,tipo_selector, selector, tiempo):
        try:
            val = self.encontrar_elemento(tipo_selector, selector, tiempo)
            val.click()
            time.sleep(tiempo)
        except TimeoutException as ex:
            print(ex.msg)
            print("No se encontro el elemento: " + selector)

    def select_checkbox_multiples(self, tipo_selector, tiempo, *args):
        try:
            for selector in args:
                val = self.encontrar_elemento(tipo_selector, selector, tiempo)
                val.click()
                time.sleep(tiempo)
        except TimeoutException as ex:
            for selector in args:
                print(ex.msg)
                print("No se encontro el elemento: " + selector)

    def existe_elemento(self, tipo_selector, selector, tiempo):
        try:
            self.encontrar_elemento(tipo_selector, selector, tiempo)
            print("El elemento {} --> existe".format(selector))
            time.sleep(tiempo)
            return "Existe"
        except TimeoutException as ex:
            print(ex.msg)
            print("No se encontro el Elemento: " + selector)
            return "No existe"

    def mouse_double_click(self, tipo_selector, selector, tiempo):
        try:
            val = self.encontrar_elemento(tipo_selector, selector, tiempo)
            achains = ActionChains(self.driver)
            achains.double_click(val).perform()

        except TimeoutException as ex:
            print(ex.msg)
            print("No se encontro el elemento: " + selector)

    def mouse_right_click(self, tipo_selector, selector, tiempo):
        try:
            val = self.encontrar_elemento(tipo_selector, selector, tiempo)
            achains = ActionChains(self.driver)
            achains.context_click(val).perform()
        except TimeoutException as ex:
            print(ex.msg)

    def mouse_drag_and_drop(self, tipo_selector, selector1, selector2, tiempo):
        try:
            val = self.encontrar_elemento(tipo_selector, selector1, tiempo)
            val2 = self.encontrar_elemento(tipo_selector, selector2, tiempo)
            achains = ActionChains(self.driver)
            achains.drag_and_drop(val, val2).perform()
        except TimeoutException as ex:
            print(ex.msg)

    def mouse_drag_and_drop_xy(self, tipo_selector, selector, x,y, tiempo):
        try:
            self.driver.switch_to.frame(0)
            val = self.encontrar_elemento(tipo_selector, selector, tiempo)
            achains = ActionChains(self.driver)
            achains.drag_and_drop_by_offset(val,x,y).perform()
            time.sleep(tiempo)
        except TimeoutException as ex:
            print(ex.msg)

    def mouse_click_xy(self, tipo_selector, selector, x, y, tiempo):
        try:
            val = self.encontrar_elemento(tipo_selector, selector, tiempo)
            achains = ActionChains(self.driver)
            achains.move_to_element_with_offset(val,x,y).click().perform()
            time.sleep(tiempo)
        except TimeoutException as ex:
            print(ex.msg)

    def text_copiar_pergar(self, tipo_selector, selector, action, tiempo):
        try:
            self.encontrar_elemento(tipo_selector, selector, tiempo)
            achains = ActionChains(self.driver)
            achains.key_down(Keys.CONTROL).send_keys(action).key_up(Keys.CONTROL).perform()
            time.sleep(tiempo)
        except TimeoutException as ex:
            print(ex.msg)