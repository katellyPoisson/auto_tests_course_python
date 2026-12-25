from selenium import webdriver
from selenium.webdriver.common.by import By
import time
from faker import Faker



try:
    browser = webdriver.Chrome()
    browser.get("http://suninjuly.github.io/huge_form.html")
    elements = browser.find_elements(By.CSS_SELECTOR,"input")

    fake = Faker()
    word = fake.word()
    
    for element in elements:
        element.send_keys(word)

    button = browser.find_element(By.CSS_SELECTOR, "button.btn")
    button.click()

finally:
    time.sleep(30)
    browser.quit()

