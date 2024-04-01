import requests

from bs4 import BeautifulSoup
from drvier_utils import _driver_init
from utils import url_classification

from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

def ABCMart():
    '''
    1. 엑셀 파일 읽어오기 - etc_url
    2.  ABC 링크 가져오기
    3. ABC 링크들 진행
    '''
    abc_urls = url_classification('abc', 'abcmart.a-rt.com')
    print(abc_urls)
    driver = _driver_init()
    for url in abc_urls:
        driver.get(url)
        wait = WebDriverWait(driver, 10)
        wait.until(EC.presence_of_element_located((By.CLASS_NAME, 'price-cost')))
        soup = BeautifulSoup(driver.page_source, 'html.parser')
        cost = driver.find_element(By.CLASS_NAME, 'price-cost').text

        brand = soup.find('a', class_='btn-brand').text
        style_code = soup.find('li', class_='style-code').text
        options = []
        option_list_element = driver.find_element(By.CLASS_NAME, 'size-list').find_elements(By.TAG_NAME, 'li')
        for option in option_list_element:
            options.append(option.text)

        print(cost)
        print(brand)
        print(options)
        print(style_code)
        break