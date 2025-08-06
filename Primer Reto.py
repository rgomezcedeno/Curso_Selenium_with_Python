import time

from selenium import webdriver
from selenium.common import TimeoutException
from selenium.webdriver.support.select import Select
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as ec
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
t=1

driver.get("https://www.seleniumeasy.com/test/input-form-demo.html")
driver.maximize_window()

try:
    time.sleep(t)
    fisrt_name = WebDriverWait(driver,10).until(ec.visibility_of_element_located((By.XPATH, "//input[contains(@name,'first_name')]")))
    fisrt_name.send_keys("Ramon")

except TimeoutException as ex:
    print(ex.msg)
    print("Elemento no encontrado")

try:
    time.sleep(t)
    last_name = WebDriverWait(driver, 10).until(ec.visibility_of_element_located((By.XPATH, "//input[contains(@name,'last_name')]")))
    last_name.send_keys("Gomez")

except TimeoutException as ex:
    print(ex.msg)
    print("Elemento no encontrado")

try:
    time.sleep(t)
    email = WebDriverWait(driver, 10).until(ec.visibility_of_element_located((By.XPATH, "//input[contains(@name,'email')]")))
    email.send_keys("ramoncgomeze@gmail.com")

except TimeoutException as ex:
    print(ex.msg)
    print("Elemento no encontrado")

try:
    time.sleep(t)
    phone_number = WebDriverWait(driver, 10).until(ec.visibility_of_element_located((By.XPATH, "//input[contains(@name,'phone_number')]")))
    phone_number.send_keys("809-998-5618")

except TimeoutException as ex:
    print(ex.msg)
    print("Elemento no encontrado")

try:
    time.sleep(t)
    address = WebDriverWait(driver, 10).until(ec.visibility_of_element_located((By.XPATH, "//input[contains(@name,'address')]")))
    address.send_keys("Santo Domingo")

except TimeoutException as ex:
    print(ex.msg)
    print("Elemento no encontrado")

try:
    time.sleep(t)
    city = WebDriverWait(driver, 10).until(ec.visibility_of_element_located((By.XPATH, "//input[contains(@name,'city')]")))
    city.send_keys("Santo Domingo Oeste")

except TimeoutException as ex:
    print(ex.msg)
    print("Elemento no encontrado")

try:
    time.sleep(t)
    stage = Select(WebDriverWait(driver, 10).until(ec.visibility_of_element_located((By.XPATH, "//Select[contains(@name,'stage')]"))))
    stage.select_by_index(5)

except TimeoutException as ex:
    print(ex.msg)
    print("Elemento no encontrado")

try:
    time.sleep(t)
    ZipCode = WebDriverWait(driver, 10).until(ec.visibility_of_element_located((By.XPATH, "//input[contains(@name,'zipconde')]")))
    ZipCode.send_keys("809")

except TimeoutException as ex:
    print(ex.msg)
    print("Elemento no encontrado")

try:
    time.sleep(t)
    webside_domainname = WebDriverWait(driver, 10).until(ec.visibility_of_element_located((By.XPATH, "//input[contains(@name,'webside_domainname')]")))
    webside_domainname.send_keys("https:ramonegomezc.com")

except TimeoutException as ex:
    print(ex.msg)
    print("Elemento no encontrado")

try:
    time.sleep(t)
    hosting = WebDriverWait(driver, 10).until(ec.visibility_of_element_located((By.XPATH, "//input[contains(@value,'yes')]")))
    hosting.click()

except TimeoutException as ex:
    print(ex.msg)
    print("Elemento no encontrado")

try:
    time.sleep(t)
    project_description = WebDriverWait(driver, 10).until(ec.visibility_of_element_located((By.XPATH, "//input[contains(@name,'proyect_description')]")))
    project_description.send_keys("Ramon")

except TimeoutException as ex:
    print(ex.msg)
    print("Elemento no encontrado")

try:
    time.sleep(t)
    send = WebDriverWait(driver, 10).until(ec.visibility_of_element_located((By.XPATH, "//input[contains(@name,'send')]")))
    send.click()

except TimeoutException as ex:
    print(ex.msg)
    print("Elemento no encontrado")

time.sleep(t)

driver.close()
