import time
from sys import executable

from selenium import webdriver
from selenium.common import TimeoutException
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By


driver = webdriver.Chrome()

t=1

driver.get('https://testpages.herokuapp.com/styled/file-upload-test.html')
driver.maximize_window()
time.sleep(t)

try:
    Buscar = WebDriverWait(driver, 5).until(EC.visibility_of_element_located((By.XPATH,'//input[contains(@id,"fileinput")]')))
    Buscar = driver.find_element(By.XPATH,'//input[contains(@id,"fileinput")]')
    Buscar.send_keys('C://Users//ragomez//PycharmProjects//Curso_selenium//Imagen//CAEI_Completo_Fondo_Azul.jpeg')
    time.sleep(t)
    driver.find_element(By.XPATH,"//input[contains(@id,'itsanimage')]").click()
    driver.find_element(By.XPATH, "//input[contains(@type,'submit')]").click()
    time.sleep(t)
except TimeoutException as ex:
    print(ex.msg)
    print('El elemento no esta disponible')

time.sleep(t)

driver.close()

