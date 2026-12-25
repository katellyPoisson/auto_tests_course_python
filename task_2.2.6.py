from selenium import webdriver
from selenium.webdriver.common.by import By
import math
import time

def calc(x):
  return str(math.log(abs(12*math.sin(int(x)))))

link = "http://suninjuly.github.io/execute_script.html"

try:
    browser = webdriver.Chrome()
    browser.get(link)

    number_for_input = browser.find_element(By.CSS_SELECTOR, "#input_value")
    number = number_for_input.text
    calculated_result = calc(number)

    input_area = browser.find_element(By.ID, "answer")
    input_area.send_keys(calculated_result)

    checkbox = browser.find_element(By.CSS_SELECTOR, '[for="robotCheckbox"]')
    checkbox.click()

    radiobutton = browser.find_element(By.CSS_SELECTOR, '[for="robotsRule"]')
    browser.execute_script("return arguments[0].scrollIntoView(true);", radiobutton)
    radiobutton.click()

    button = browser.find_element(By.CSS_SELECTOR,'.btn')
    button.click()

finally:
    time.sleep(30)
    browser.quit()

"""
извлечение текста из алерта для простоты, тоже ознакомиться
***answer = browser.switch_to.alert.text
    print(answer.split()[-1])"""

