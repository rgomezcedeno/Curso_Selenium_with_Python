import time

from selenium import webdriver
from selenium.common import TimeoutException
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as ec
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.get("https://pixabay.com/es/")
driver.maximize_window()

t = 3
time.sleep(t)

try:
    buscar = WebDriverWait(driver, 5).until(ec.visibility_of_element_located((By.XPATH,"//a[@href='/es/images/search/?order=ec'][contains(.,'Descubre más')]")))
    ir=driver.execute_script("arguments[0].scrollIntoView();",buscar)
    time.sleep(t)

except TimeoutException as ex:
    print(ex.msg)
    print("El elemento no esta disponible")

time.sleep(t)

#driver.close()