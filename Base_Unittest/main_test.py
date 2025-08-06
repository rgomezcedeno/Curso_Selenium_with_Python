import time
import unittest
from selenium import webdriver

class MainTest(unittest.TestCase):

    def setUp(self):
        self.driver = webdriver.Chrome()
        self.driver.maximize_window()

    def test_navegador_open(self):
        driver = self.driver
        driver.get("https://www.google.com")
        #self.assertIs("Google", self.driver.title)
        time.sleep(5)

    def tearDown(self):
        driver = self.driver
        driver.quit()

if __name__ == "__main__":
    unittest.main()

