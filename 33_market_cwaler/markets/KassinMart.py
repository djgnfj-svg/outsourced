import requests

from bs4 import BeautifulSoup
from drvier_utils import _driver_init
from excel_utils import _save_excel
from utils import _custom_sleep, url_classification

from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

def KassinaMart(file_name:str):
    abc_urls = url_classification('카시나', 'kasina.co.kr')
    shop = '카시나'

    driver = _driver_init()
    rtn = []
    for url in abc_urls:
        driver.get(url)
        wait = WebDriverWait(driver, 10)
        wait.until(EC.presence_of_element_located((By.CLASS_NAME, 'c-flag__item')))
        wait.until(EC.presence_of_element_located((By.CLASS_NAME, 'dot-list')))
        wait.until(EC.presence_of_element_located((By.CLASS_NAME, 'dtl-price__discount')))
        # 로딩을 위한 대기명령
        _custom_sleep()
        soup = BeautifulSoup(driver.page_source, 'html.parser')
        brand = soup.find('span', class_='c-flag__item').text
        style_code = soup.find('ul', class_='dot-list').find('li').text.replace('STYLE NO: ', '')
        cost = driver.find_element(By.CLASS_NAME, 'dtl-price__discount').find_element(By.TAG_NAME, 'strong').text.replace(',', '').replace('￦', '')

        options = []
        option_list_element = driver.find_elements(By.CLASS_NAME, 'c-chip')
        for option in option_list_element:
            if option.get_attribute('disabled') is None:
                options.append(option.get_attribute('id'))
        rtn.append([brand, style_code, cost, shop, url] + options)
    driver.quit()
    _save_excel(file_name, rtn, '카시나')
    return rtn