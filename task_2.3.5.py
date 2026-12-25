from selenium import webdriver
from selenium.webdriver.common.by import By
import math
import time

def calc(x):
  return str(math.log(abs(12*math.sin(int(x)))))

link = "http://suninjuly.github.io/redirect_accept.html"

try:
    browser = webdriver.Chrome()
    browser.get(link)

    button = browser.find_element(By.CSS_SELECTOR,'.btn')
    button.click()

    new_window = browser.window_handles[1]
    browser.switch_to.window(new_window)

    number_for_input = browser.find_element(By.CSS_SELECTOR, "#input_value")
    number = number_for_input.text
    calculated_result = calc(number)

    input_area = browser.find_element(By.ID, "answer")
    input_area.send_keys(calculated_result)

    button = browser.find_element(By.CSS_SELECTOR, '.btn')
    button.click()

    answer = browser.switch_to.alert.text
    print(answer.split()[-1])

finally:
    time.sleep(30)
    browser.quit()