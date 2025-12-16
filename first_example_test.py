from selenium.webdriver.common.by import By
from selenium import webdriver
from selenium.webdriver.common.keys import Keys
import pytest

driver = webdriver.Chrome()
driver.get('https://www.cian.ru')
driver.find_element(By.XPATH, "//li[@data-testid='nav-item']//a[contains(text(), 'Новостройки')]").click()
buttn_name = driver.find_element(By.XPATH, "//a[@data-mark='FiltersSearchButton']")
# Проверка
assert buttn_name.text == 'Найти'
driver.close()