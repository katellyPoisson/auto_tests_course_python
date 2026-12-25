from selenium import webdriver
from selenium.webdriver.common.by import By
import time
import os

link = "http://suninjuly.github.io/file_input.html"

with open("test.txt", "w") as file:
    content = file.write("ohohoho")

current_dir = os.path.abspath(os.path.dirname(__file__))
file_path = os.path.join(current_dir, 'test.txt')

try:
    browser = webdriver.Chrome()
    browser.get(link)

    input1 = browser.find_element(By.CSS_SELECTOR,'[name = "firstname"]')
    input1.send_keys("Marina")
    input2 = browser.find_element(By.CSS_SELECTOR,'[name = "lastname"]')
    input2.send_keys("No Marina")
    input3 = browser.find_element(By.CSS_SELECTOR,'[name = "email"]')
    input3.send_keys("check@mail.com")

    photo = browser.find_element(By.CSS_SELECTOR, "#file")
    photo.send_keys(file_path)

    button = browser.find_element(By.CSS_SELECTOR,'.btn')
    button.click()

finally:
    time.sleep(30)
    browser.quit()


"""
чужой варик очень красивый

import os
from selenium import webdriver

browser = webdriver.Chrome()
browser.get('http://suninjuly.github.io/file_input.html')

file_path = os.path.join(os.path.abspath(os.path.dirname(__file__)), 'data.txt')

if not os.path.exists(file_path):
    with open(file_path, 'w') as f:
        pass

inputs = ['Aleksey', 'Bychutkin', 'test@gmail.com', file_path]

for element, value in zip(browser.find_elements_by_tag_name('input'), inputs):
    element.send_keys(value)

browser.find_element_by_css_selector('button.btn').click()"""