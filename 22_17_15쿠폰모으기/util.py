import json
import time
import random

from selenium import webdriver
from selenium.webdriver.common.desired_capabilities import DesiredCapabilities

def _custom_sleep(min=1, max=2):
    time.sleep(random.uniform(min, max))

def _get_secrets(name):
    with open('user.json', 'r', encoding='utf-8') as f:
        token = json.load(f)[name]
    return token


def _driver_init():
    options = webdriver.ChromeOptions()
    user_data = _get_secrets('Chrome')
    options.add_argument(f"--user-data-dir={user_data}")
    options.add_argument("disable-gpu")
    options.add_argument('--no-sandbox')
    options.add_argument('--disable-dev-shm-usage')
    options.add_experimental_option('excludeSwitches', ['enable-automation'])
    options.add_experimental_option("detach", True)

    options.set_capability("pageLoadStrategy", "eager")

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