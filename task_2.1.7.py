from selenium import webdriver
from selenium.webdriver.common.by import By
import time
import math

link = "http://suninjuly.github.io/get_attribute.html"

def calc(x):
  return str(math.log(abs(12*math.sin(int(x)))))

try:
    browser = webdriver.Chrome()
    browser.get(link)

    number_for_input = browser.find_element(By.CSS_SELECTOR, '#treasure')
    number = number_for_input.get_attribute("valuex")
    calculated_result = calc(number)

    input_area = browser.find_element(By.CSS_SELECTOR, "#answer")
    input_area.send_keys(calculated_result)

    css_list = ['#robotCheckbox', '#robotsRule', '.btn']

    for css in css_list:
        element = browser.find_element(By.CSS_SELECTOR,css)
        element.click()

finally:
    time.sleep(30)
    browser.quit()