import requests

from bs4 import BeautifulSoup
from drvier_utils import _driver_init
from excel_utils import _save_excel
from utils import _custom_sleep, urls_classification

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

def OnTheSpotMart(file_name:str,sold_out_file_name:str, driver: webdriver.Chrome):
    key_word = '온더스팟'
    urls = urls_classification(key_word, 'onthespot.co.k')

    rtn = []
    sold_out = []
    shop = key_word
    for url in urls:
        driver.get(url)
        _custom_sleep(2,5)
        wait = WebDriverWait(driver, 10)
        wait.until(EC.presence_of_element_located((By.CLASS_NAME, 'btn-brand')))
        wait.until(EC.presence_of_element_located((By.CLASS_NAME, 'prod-code-list')))
        wait.until(EC.presence_of_element_located((By.CLASS_NAME, 'price-cost')))
        # 로딩을 위한 대기명령
        _custom_sleep()
        soup = BeautifulSoup(driver.page_source, 'html.parser')
        brand = soup.find('a', class_='btn-brand').text
        style_code = soup.find('ul', class_='prod-code-list').find('li').text.replace('스타일코드', '')
        cost = driver.find_element(By.CLASS_NAME, 'price-cost').text.replace(',', '')

        options = []
        option_list_element = driver.find_element(By.CLASS_NAME, 'size-list').find_elements(By.TAG_NAME, 'li')
        for option in option_list_element:
            if "sold-out" not in option.find_element(By.TAG_NAME, 'button').get_attribute('class'):
                options.append(option.text)
        rtn.append([brand, style_code, cost, shop, url] + options)
    _save_excel(file_name, rtn, key_word)
    return rtn