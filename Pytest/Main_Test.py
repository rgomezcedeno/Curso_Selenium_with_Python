import pytest
from selenium import webdriver
from Funciones_V2 import FuncionesGobles

tiempo = 0.5

@pytest.fixture
def driver():
    #Setup: Inicializa el navegador
    driver = webdriver.Chrome()
    yield driver

    #Teardown: Cierra el navegador al final de la prueba
    driver.quit()

def test01_login_usuario_invalido(driver):
    f = FuncionesGobles(driver)
    f.navegar("https://admin-demo.nopcommerce.com/login?ReturnUrl=%2Fadmin%2F",tiempo)
    f.texto_mejorada("id","Email", "ramon@mail.com", tiempo)
    f.texto_mejorada("id", "Password", "12g34", tiempo)
    f.click_botton("xpath", "//button[@type='submit'][contains(.,'Log in')]", tiempo)

    error_elemento = f.encontrar_elemento("xpath", "//li[contains(text(), 'No customer account found')]", tiempo)
    #assert error_elemento is not None, "El mensaje de error no se encontro"
    #assert error_elemento.text.strip() == "No customer account found", "El mensaje de error no es el esperado"
    if error_elemento.text == "No customer account found":
        print("El Error es Correcto")
    else:
        print("No esta bien el error")

def test02_login_usuario_invalido2(driver):
    f = FuncionesGobles(driver)
    f.navegar("https://admin-demo.nopcommerce.com/login?ReturnUrl=%2Fadmin%2F", tiempo)
    f.texto_mejorada("id", "Email", "ramon", tiempo)
    f.texto_mejorada("id", "Password", "1234", tiempo)
    f.click_botton("xpath", "//button[@type='submit'][contains(.,'Log in')]", tiempo)

    error_elemento = f.encontrar_elemento("id", "Email-error", tiempo)
    # assert error_elemento is not None, "El mensaje de error no se encontro"
    # assert error_elemento.text.strip() == "No customer account found", "El mensaje de error no es el esperado"
    if error_elemento.text == "Wrong email":
        print("Email no valido prueba exitosa")
    else:
        print("Prueba de Email no Exitosa")

def test03_login_usuario_invalido3(driver):
    f = FuncionesGobles(driver)
    f.navegar("https://admin-demo.nopcommerce.com/login?ReturnUrl=%2Fadmin%2F",tiempo)
    f.texto_mejorada("id","Email", "admin@yourstore.com", tiempo)
    f.texto_mejorada("id", "Password", "admin", tiempo)
    f.click_botton("xpath", "//button[@type='submit'][contains(.,'Log in')]", tiempo)

    error_elemento = f.encontrar_elemento("xpath", "//h1[contains(.,'Dashboard')]", tiempo)
    #assert error_elemento is not None, "El mensaje de error no se encontro"
    #assert error_elemento.text.strip() == "No customer account found", "El mensaje de error no es el esperado"
    if error_elemento.text == "Dashboard":
        print("Login Exitoso")
    else:
        print("Error login")


def test04():
    print("Demo 4")