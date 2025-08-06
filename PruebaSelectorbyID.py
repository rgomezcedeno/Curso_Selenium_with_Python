import time

from selenium import webdriver
from selenium.webdriver.common.by import By


driver = webdriver.Chrome()

driver.get("https://demoqa.com/text-box")
driver.maximize_window()
time.sleep(1)

#Campo Full Name
#nom = driver.find_element_by_xpath('//*[@id="userName"]') -- metodo obsoleto
nom = driver.find_element(By.ID,'userName')
nom.send_keys("Ramon")
time.sleep(1)

#Campo Email
driver.find_element(By.ID  ,value='userEmail').send_keys('ramongomezce@gmail.com')
time.sleep(1)

#Campo Current Address
driver.find_element(By.ID,'currentAddress').send_keys('Dirección 1')
time.sleep(1)

#Campo Permanent Address
driver.find_element(By.ID,'permanentAddress').send_keys('Dirección 2')
time.sleep(1)

driver.execute_script('window.scrollTo(0,300)')
time.sleep(2)

#Boton Submit
driver.find_element(By.ID,'submit').click()
time.sleep(5)

driver.close()