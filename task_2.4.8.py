from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import math

def calc(x):
  return str(math.log(abs(12*math.sin(int(x)))))

link = "http://suninjuly.github.io/explicit_wait2.html"

browser = webdriver.Chrome()
browser.get(link)

wait = WebDriverWait(browser, 15).until(
        EC.text_to_be_present_in_element((By.CSS_SELECTOR, "#price"), "$100" ))
button_for_price = browser.find_element(By.CSS_SELECTOR, '#book')
button_for_price.click()

button = browser.find_element(By.CSS_SELECTOR, '#solve')
browser.execute_script("return arguments[0].scrollIntoView(true);", button)

number_for_input = browser.find_element(By.CSS_SELECTOR, "#input_value")
number = number_for_input.text
calculated_result = calc(number)

input_area = browser.find_element(By.ID, "answer")
input_area.send_keys(calculated_result)

#button = browser.find_element(By.CSS_SELECTOR, '#solve')
button.click()

answer = browser.switch_to.alert.text
print(answer.split()[-1])
