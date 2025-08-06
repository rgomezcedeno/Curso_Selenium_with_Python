import time

from selenium import webdriver
from selenium.common import TimeoutException
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as ec
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.get("https://demoga.com/text-box")
driver.maximize_window()

t = 2

time.sleep(t)

try:
    btn = WebDriverWait(driver, 10).until(ec.presence_of_element_located((By.XPATH, "//button[contains(@id,'submit')]")))
    if btn.is_enabled():
        print("Puede dar click")
    else:
        print("No puedes dar click")

except TimeoutException as ex:
    print(ex.msg)
    print("Elemento no encontrado")

time.sleep(t)

driver.quit()
