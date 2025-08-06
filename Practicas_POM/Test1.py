import unittest

from selenium import webdriver
from Funciones.Funciones import FuncionesGobles
from Funciones.Page_Login import  PaginaLogin




class BaseTest(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        cls.driver = webdriver.Chrome()
        cls.driver.maximize_window()
        cls.driver.get("https://www.saucedemo.com/")

    def test01_funcion_saludo(self):
        f=FuncionesGobles(self.driver)
        f.saludos()

    def test02_funcion_tiempo(self):
        f = FuncionesGobles(self.driver)
        f.tiempo(5)
        print("Funcion tiempo ejectuado")

    def test03_navegar(self):
        f = FuncionesGobles(self.driver)
        f.navegar("https://www.saucedemo.com/",1)

    def test04_colocar_texto_by_xpath(self):
        f=FuncionesGobles(self.driver)
        f.navegar("https://www.saucedemo.com/",1)
        f.texto_xpath("//input[contains(@id, 'user-name')]","Ramon Gomez XPATH",1)
        f.texto_xpath("//input[contains(@id, 'password')]", "Admin123", 1)

    def test05_colocar_texto_by_id(self):
        f = FuncionesGobles(self.driver)
        f.navegar("https://www.saucedemo.com/",1)
        f.texto_id("user-name","Ramon Gomez ID ",1)
        f.texto_id("password","Admin123",1)

    def test06_colocar_texto_by_xpath_mejorado(self):
        f = FuncionesGobles(self.driver)
        f.navegar("https://www.saucedemo.com/",1)
        f.texto_mejorada("xpath","//input[contains(@id, 'user-name')]","Ramon Gomez XPATH_MEJORADO",1)
        f.texto_mejorada("xpath","//input[contains(@id, 'password')]", "Admin123", 1)

    def test07_dar_click_bonto_by_xpath(self):
        f = FuncionesGobles(self.driver)
        f.navegar("https://www.saucedemo.com/",1)
        f.click_boton_xpath("//input[contains(@id, 'login-button')]",3)
        self.driver.refresh()
        f.texto_mejorada("xpath","//input[contains(@id, 'user-name')]","Ramon Gomez XPATH_MEJORADO",1)
        f.click_boton_id("login-button",5)

    def test08_reutilizar_funcion(self):
        pg = PaginaLogin(self.driver)
        pg.login_master("https://www.saucedemo.com/","Ramon Reutilizable","Admin123",1)

    def test09_seleccionar_texto_listadesplegableby_xpath(self):
        f = FuncionesGobles(self.driver)
        f.navegar("https://practice.expandtesting.com/dropdown",1)
        f.select_elemento_by_xpath("//*[@id='dropdown']", "1", 2)

    def test10_seleccionar_texto_listadesplegable_by_id(self):
        f = FuncionesGobles(self.driver)
        f.navegar("https://practice.expandtesting.com/dropdown",2)
        f.select_elemento_by_id("dropdown","1",2)

    def test11_seleccinar_texto_listadesplegable_by_tipo(self):
        f = FuncionesGobles(self.driver)
        f.navegar("https://practice.expandtesting.com/dropdown",2)
        f.select_elemento_by_tipo("xpath","//*[@id='dropdown']","value","1",2)

    def test12_upload_file(self):
        f = FuncionesGobles(self.driver)
        f.navegar("https://testpages.herokuapp.com/styled/file-upload-test.html",2)
        f.upload_file("id","fileinput","C://Users//ragomez//PycharmProjects//Curso_selenium//Imagen//CAEI_Completo_Fondo_Azul.jpeg",2)

    def test13_select_checkbox(self):
        f = FuncionesGobles(self.driver)
        f.navegar("https://app.endtest.io/guides/docs/how-to-test-checkboxes/",2)
        f.select_checkbox("id","pet1",2)

    def test13_select_checkbox_multiple(self):
        f = FuncionesGobles(self.driver)
        f.navegar("https://app.endtest.io/guides/docs/how-to-test-checkboxes/",2)
        for n in range(1,4):
            f.select_checkbox_multiples("xpath",1, "//*[@id='pet"+str(n)+"']")

    @classmethod
    def tearDownClass(cls):
        cls.driver.quit()

if __name__ == "__main__":
    unittest.main(verbosity=2)
