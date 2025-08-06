import allure
import pytest

from allure_commons.types import AttachmentType
from selenium import webdriver
from Funciones_V2 import FuncionesGobles

tiempo=0.5

def get_login_user_password():
    return[
        ("Ramon", "1234"),
        ("Eduardo", "2134"),
        ("Gomez", "1242"),
        ("Cedeño", "1334"),
    ]

@pytest.fixture()
def driver():
    driver = webdriver.Chrome()
    f = FuncionesGobles(driver)
    f.navegar("https://admin-demo.nopcommerce.com/login?ReturnUrl=%2Fadmin%2F",tiempo)
    yield driver
    driver.quit()

@pytest.fixture()
def log_on_failure(request, driver):
    yield
    item = request.node
    if item.rep_call.failed:
        allure.attach(driver.get_screenshot_as_png(), name="Captura_Error", attachment_type= AttachmentType.PNG)

@pytest.fixture(scope="module")
def setup_and_teardown2():
    driver2 = webdriver.Chrome()
    f = FuncionesGobles(driver2)
    f.navegar("https://google.com",tiempo)
    yield driver2
    driver2.quit()

@pytest.mark.usefixtures("setup_and_teardown2")
def test_mark():
    print("Preuba de decoradores pytest")

@pytest.mark.login_incorrecto
@pytest.mark.parametrize("user,password",get_login_user_password())
def test01_login_incorrecto(driver, user, password):
    f = FuncionesGobles(driver)
    f.texto_mejorada("id", "Email",user, tiempo)
    f.texto_mejorada("id","Password", password,tiempo)
    f.click_botton("xpath","//button[@type='submit'][contains(.,'Log in')]", tiempo)
    allure.attach(driver.get_screenshot_as_png(),name="login_incorrecto",attachment_type=AttachmentType.PNG)


@pytest.mark.usefixtures("log_on_failure")
@pytest.mark.run
def test02_login_dashboard(driver):
    f = FuncionesGobles(driver)
    f.texto_mejorada("id", "Email","admin@yourstore.com", tiempo)
    f.texto_mejorada("id","Password","admin",tiempo)
    f.click_botton("xpath","//button[@type='submit'][contains(.,'Log in')]", tiempo)
    allure.attach(driver.get_screenshot_as_png(), name="click_boton_login", attachment_type= AttachmentType.PNG)
    f.click_botton("xpath","(//p[contains(.,'Catalog')])[1]", tiempo)
    f.click_botton("xpath", "(//p[contains(.,'Products')])[1]", tiempo)
    allure.attach(driver.get_screenshot_as_png(), name="Acceso_pantalla_productos", attachment_type= AttachmentType.PNG)
    f.texto_mejorada("id","SearchProductName","computer",tiempo)
    f.click_botton("id", "search-products", tiempo)
    allure.attach(driver.get_screenshot_as_png(), name="Click_boton_buscar_producto", attachment_type= AttachmentType.PNG)
    assert 1==2


def test03_agregar_producto(driver):
    f = FuncionesGobles(driver)
    f.texto_mejorada("id", "Email","admin@yourstore.com", tiempo)
    f.texto_mejorada("id","Password","admin",tiempo)
    f.click_botton("xpath","//button[@type='submit'][contains(.,'Log in')]", tiempo)
    allure.attach(driver.get_screenshot_as_png(), name="click_boton_login", attachment_type=AttachmentType.PNG)
    f.click_botton("xpath","(//p[contains(.,'Catalog')])[1]", tiempo)
    f.click_botton("xpath", "(//p[contains(.,'Products')])[1]", tiempo)
    allure.attach(driver.get_screenshot_as_png(), name="Acceso_pantalla_productos", attachment_type=AttachmentType.PNG)
    f.click_botton("xpath", "//a[@href='Admin/Product/Create']", tiempo)
    allure.attach(driver.get_screenshot_as_png(), name="Pantalla_Crear_producto", attachment_type=AttachmentType.PNG)
    f.texto_mejorada("id", "Name", "Laptop Dell", tiempo)
    f.texto_mejorada("id", "ShortDescription", "Laptop modelo nuevo tipo dell", tiempo)
    allure.attach(driver.get_screenshot_as_png(), name="llenado_Formulario_crear_producto_screenshot1", attachment_type=AttachmentType.PNG)
    f.click_botton("xpath", "//span[@class='tox-mbtn__select-label'][contains(., 'File')]", tiempo)
    f.click_botton("xpath", "//div[@class='tox-collection__item-label'[contains(., 'New document')]]", tiempo)
    driver.switch_to.frame(0)
    f.texto_mejorada("id", "tynymce", "Descripcion Larga", tiempo)
    allure.attach(driver.get_screenshot_as_png(), name="llenado_Formulario_crear_producto_screenshot2", attachment_type=AttachmentType.PNG)
