from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import pytest
from selenium import webdriver

@pytest.fixture()
def driver():
    driver = webdriver.Chrome()
    yield driver
    driver.quit()

class TestCianBtnName:

    def test_name(self, driver):
        driver.get('https://www.cian.ru')
        driver.find_element(By.XPATH, "//li[@data-testid='nav-item']//a[contains(text(), 'Новостройки')]").click()
        buttn_name = driver.find_element(By.XPATH, "//a[@data-mark='FiltersSearchButton']")
        # Проверка
        assert buttn_name.text == 'Найти'