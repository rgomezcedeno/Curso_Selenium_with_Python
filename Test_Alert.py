import time

from selenium import webdriver
from selenium.common import TimeoutException
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as ec
from selenium.webdriver.common.by import By



driver = webdriver.Chrome()
driver.get("https://mdbootstrap.com/docs/standard/extended/modal-onload/")
driver.maximize_window()

def resaltar_elemento(drive_navegador,elemento):
    drive_navegador.execute_script("arguments[0].style.border='3px solid red'",elemento)
    time.sleep(0.5)

t=3

time.sleep(t)

try:
    WebDriverWait(driver,5).until(ec.element_to_be_clickable((By.XPATH, '//*[@id="accept_cookies_btn"]')))
    modalcookies = driver.find_element(By.XPATH, '//*[@id="accept_cookies_btn"]')
    resaltar_elemento(driver,modalcookies)
    modalcookies.click()
except TimeoutException as ex:
    print("Elemento no encontrado")

driver.quit()
