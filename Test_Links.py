import time

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as ec
from selenium.webdriver.support.ui import WebDriverWait
from selenium.common.exceptions import TimeoutException

driver = webdriver.Chrome()
driver.get("https://testpages.herokuapp.com/styled/file-upload-test.html")
driver.maximize_window()

t= 2

try:
    WebDriverWait(driver, 10).until(ec.presence_of_element_located((By.NAME, "a")))
    links = driver.find_elements(By.NAME,"a")
    print("El numero de Links que hay en la pagina es: ",len(links))

except TimeoutException as ex:
    print(ex.msg)
    print("Elemento no encontrado")

time.sleep(t)

driver.close()