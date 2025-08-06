import time
import unittest


from selenium import webdriver
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as ec
from selenium.webdriver.common.by import By

#from Funciones.Funciones import FuncionesGobles
from Funciones.Funciones_V2 import FuncionesGobles
from selenium.webdriver import ActionChains, Keys


class BaseTest(unittest.TestCase):

    def setUp(self):
        self.driver = webdriver.Chrome()
        self.tiempo = 3

    def test01_login(self):
        f= FuncionesGobles(self.driver)
        f.navegar("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login",self.tiempo)
        f.texto_mejorada("xpath", "//*[@id='app']/div[1]/div/div[1]/div/div[2]/div[2]/form/div[1]/div/div[2]/input", "Admin", self.tiempo)
        f.texto_mejorada("xpath", "//*[@id='app']/div[1]/div/div[1]/div/div[2]/div[2]/form/div[2]/div/div[2]/input", "admin123", self.tiempo)
        f.click_botton("xpath", "//*[@id='app']/div[1]/div/div[1]/div/div[2]/div[2]/form/div[3]/button", self.tiempo)

        btn_admin = WebDriverWait(self.driver, 10).until(ec.visibility_of_element_located((By.XPATH, "//*[@id='app']/div[1]/div[1]/aside/nav/div[2]/ul/li[1]/a/span")))
        btn_admin.click()

        btn_user_management = WebDriverWait(self.driver, 10).until(ec.visibility_of_element_located((By.XPATH, "//*[@id='app']/div[1]/div[1]/header/div[2]/nav/ul/li[1]/span")))
        btn_user_management.click()

        btn_user = WebDriverWait(self.driver, 10).until(ec.visibility_of_element_located((By.XPATH, "//*[@id='app']/div[1]/div[1]/header/div[2]/nav/ul/li[1]/ul/li/a")))
        btn_user.click()

        #actionchains = ActionChains(self.driver)
        #actionchains.move_to_element(btn_admin).click().perform()
        #actionchains.move_to_element(btn_user_management).move_to_element(btn_user).click().perform()

        time.sleep(self.tiempo)

    def test02_mouse_double_click(self):

        f = FuncionesGobles(self.driver)
        f.navegar("https://demoqa.com/buttons",self.tiempo)

        elemento = WebDriverWait(self.driver, 10).until(ec.visibility_of_element_located((By.ID, "doubleClickBtn")))
        self.driver.execute_script("arguments[0].scrollIntoView();",elemento)

        achains = ActionChains(self.driver)
        achains.double_click(elemento).perform()

        time.sleep(self.tiempo)

    def test03_mouse_double_click_v2(self):
        f = FuncionesGobles(self.driver)
        f.navegar("https://demoqa.com/buttons",self.tiempo)
        f.mouse_double_click("id", "doubleClickBtn", self.tiempo)

    def test04_mouse_right_click(self):
        f = FuncionesGobles(self.driver)
        f.navegar("https://demoqa.com/buttons",self.tiempo)
        f.mouse_right_click("id", "rightClickBtn" ,self.tiempo)
        time.sleep(self.tiempo)

    def test05_mouse_drag_and_drop(self):
        f = FuncionesGobles(self.driver)
        f.navegar("https://testpages.herokuapp.com/styled/drag-drop-javascript.html", self.tiempo)
        f.mouse_drag_and_drop("id", "draggable1","droppable1", self.tiempo)
        f.mouse_drag_and_drop("id", "draggable2", "droppable2", self.tiempo)

    def test06_mouse_drag_and_drop_xy(self):
        f = FuncionesGobles(self.driver)
        f.navegar("https://jqueryui.com/draggable/", self.tiempo)
        f.mouse_drag_and_drop_xy("id", "draggable", "150", "180", self.tiempo)

    def test07_mouse_click_xy(self):
        f = FuncionesGobles(self.driver)
        f.navegar("https://jqueryui.com/draggable/", self.tiempo)
        f.mouse_click_xy("xpath", "//*[@id='menu-top']/li[1]/a","500","0", self.tiempo)

    def test08_texto_copia_pegar(self):
        f = FuncionesGobles(self.driver)
        f.navegar("https://demoqa.com/automation-practice-form",self.tiempo)
        f.texto_mejorada("id", "firstName", "ramon", self.tiempo)

        f.text_copiar_pergar("id", "firstName","a",self.tiempo)
        actionchains = ActionChains(self.driver)
        f.text_copiar_pergar("id", "firstName", "c", self.tiempo)
        actionchains.key_down(Keys.TAB).perform()
        f.text_copiar_pergar("id", "lastName", "v", self.tiempo)
        actionchains.key_down(Keys.TAB).perform()
        f.text_copiar_pergar("id", "userEmail", "v", self.tiempo)
        actionchains.send_keys("@gmail.com").perform()
        time.sleep(self.tiempo)


    def tearDown(self):
        self.driver.quit()


if __name__ == '__main__':
    unittest.main()
