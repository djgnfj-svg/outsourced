import json
import time
import random

from selenium import webdriver

def _custom_sleep(min=2, max=4):
    time.sleep(random.uniform(min, max))

def _get_secrets(name):
    with open('user.json', 'r', encoding='utf-8') as f:
        token = json.load(f)[name]
    return token

def _driver_init():
    user_data = _get_secrets('Chrome')
    options = webdriver.ChromeOptions()
    options.add_argument("disable-gpu")
    options.add_argument('--no-sandbox')
    options.add_argument('--disable-dev-shm-usage')
    options.add_argument(f"--user-data-dir={user_data}")
    options.add_experimental_option('excludeSwitches', ['enable-automation'])
    options.add_experimental_option("detach", True)

    driver = webdriver.Chrome(options=options)
    driver.maximize_window()
    driver.implicitly_wait(15)
    return driver

def _driver_restart(driver):
    driver.close()
    driver.quit()
    _custom_sleep(10, 15)
    driver = _driver_init()
    return driver

def extract_price(element):
    price = element.text.replace('원', '').replace(',', '')
    return int(price) if price.isdigit() else None