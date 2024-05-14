import requests
from bs4 import BeautifulSoup
import json
import re
from selenium import webdriver
from selenium.webdriver.common.by import By

def _driver_init():
    options = webdriver.ChromeOptions()
    # 자기 크롬으로
    # user_data = _get_secrets('Chrome')
    # options.add_argument(f"user-data-dir={user_data}")
    
    options.add_argument("headless")
    options.add_experimental_option("excludeSwitches", ["enable-logging"])
    options.add_argument("disable-gpu")
    options.add_experimental_option('useAutomationExtension', False)

    driver = webdriver.Chrome(options=options)

    driver.implicitly_wait(8)
    driver.maximize_window()
    return driver
# url = 'https://smartstore.naver.com/ddorongm/products/10268651564'
# headers = {
#     'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36'
# }

# response = requests.get(url, headers=headers)
# html = response.text
# print(html)

driver = _driver_init()
url = 'https://smartstore.naver.com/ddorongm/products/10268651564'
driver.get(url)
html = driver.page_source
soup = BeautifulSoup(html, 'html.parser')
script = soup.find('div', class_='_1eddO7u4UC')
print(script)


# a = script.text
# print(a)
# json_data = json.loads(a)

# for i in json_data['props']['pageProps']['initialState']['products']['list']:
#     print(i['item']['productTitle'])
#     print(i['item']['lowPrice'])
#     print(i['item']['imageUrl'])
#     # print(i['item']['productUrl'])
#     print('---------------------------------')