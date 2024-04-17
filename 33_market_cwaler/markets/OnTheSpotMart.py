import requests

from bs4 import BeautifulSoup
from drvier_utils import _driver_init
from excel_utils import _save_excel
from utils import _custom_sleep, urls_classification, urls_remove

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
def sold_out_logic(sold_out_list:list, url:str, key_word:str):
    sold_out_list.append(["품절", url])
    # urls_remove(key_word, url)
    _custom_sleep(2,5)

def OnTheSpotMart(file_name:str,sold_out_file_name:str, error_file_name:str,driver: webdriver.Chrome):
    key_word = '온더스팟'
    urls = urls_classification(key_word, 'onthespot.co.k')

    rtn = []
    sold_out = []
    error_urls = []
    shop = key_word
    for url in urls:
        try :
            driver.get(url)
            _custom_sleep(2,5)
            #풀절로직
            temp_soup = BeautifulSoup(driver.page_source, 'html.parser')
            temp = temp_soup.find('p', class_='pictogram-text size-3 text-medium')
            if temp:
                if "페이지를 찾을 수 없습니다" in temp.text:
                    sold_out_logic(sold_out, url, key_word)
                    continue
            temp = temp_soup.find('div', class_='btn-wrap col-1')
            if temp:
                if "SOLD OUT" in temp.text:
                    sold_out_logic(sold_out, url, key_word)
                    continue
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
        except:
            error_urls.append(["오류", url])
            continue
    _save_excel(file_name, rtn, key_word)
    _save_excel(sold_out_file_name, sold_out, key_word, True)
    _save_excel(error_file_name, error_urls, key_word, error=True)
    return rtn