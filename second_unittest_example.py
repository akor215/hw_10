from selenium.webdriver.common.by import By
from selenium import webdriver
from selenium.webdriver.common.keys import Keys
import unittest

class CianBtnNameChecking(unittest.TestCase):
    def setUp(self):
        self.driver = webdriver.Chrome()

    def test_cian_btn_name(self):
        driver = self.driver
        driver.get('https://www.cian.ru')
        driver.find_element(By.XPATH, "//li[@data-testid='nav-item']//a[contains(text(), 'Новостройки')]").click()
        buttn_name = driver.find_element(By.XPATH, "//a[@data-mark='FiltersSearchButton']")
        # Проверка
        assert buttn_name.text == 'Найти'

    def teardown(self):
        self.driver.close()

if __name__ == '__main__':
    unittest.main()