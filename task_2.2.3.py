from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
import time

link = "http://suninjuly.github.io/selects1.html"

try:
    browser = webdriver.Chrome()
    browser.get(link)

    number_one = browser.find_element(By.CSS_SELECTOR, "#num1")
    number_one_for_input = number_one.text
    number_two = browser.find_element(By.CSS_SELECTOR, "#num2")
    number_two_for_input = number_one.text
    sum = int(number_one_for_input) + int(number_two_for_input)
    str_sum = str(sum)

    input_area = browser.find_element(By.CSS_SELECTOR, "#dropdown")
    input_area.click()
    sum_in_area = Select(browser.find_element(By.CSS_SELECTOR, "select"))
    sum_in_area.select_by_value(str_sum)

    button = browser.find_element(By.CSS_SELECTOR, ".btn")
    button.click()

finally:
    time.sleep(30)
    browser.quit()