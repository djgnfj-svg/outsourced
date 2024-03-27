
from selenium import webdriver
from bs4 import BeautifulSoup

options = webdriver.ChromeOptions()
options.add_argument("disable-gpu")
options.add_experimental_option("detach", True)

driver = webdriver.Chrome(options=options)
driver.maximize_window()
driver.implicitly_wait(8)

driver.get('https://www.lotteon.com/p/product/LO2200000000001')
driver.implicitly_wait(8)

import time

time.sleep(5)