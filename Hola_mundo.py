from selenium import webdriver
from selenium.webdriver.common.keys import Keys

#La siguiente linea ya no se utiliza en las versiones de Selenium 4+
#driver=webdriver.Chrome(executable_path=r"C:\Users\ragomez\OneDrive - Consorcio Azucarero de Empresas Industriales CAEI\Documents\REGC\CAPACITACION\Master Selenium con Python Test Qa Automation (ESPAÑOL)\Driver Navegador\chromedriver-win64\chromedriver.exe")
driver = webdriver.Chrome()

driver.get("https://www.google.com")
print("Bienvenido a Selenium")
print(driver.title)

driver.close()

