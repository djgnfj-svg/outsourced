import requests

from bs4 import BeautifulSoup
from drvier_utils import _driver_init
from excel_utils import _save_excel
from utils import _custom_sleep, _get_delay, urls_classification, urls_remove

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

def get_style_code(soup: BeautifulSoup):
    if soup.find_all('ul', class_='dot-list').__len__() == 1:
        style_code = soup.find('ul', class_='dot-list').find('li').text.replace('STYLE NO: ', '')
    else:
        style_code = soup.find_all('ul', class_='dot-list')[1].find('li').text.replace('STYLE NO: ', '') 
    return style_code

def sold_out_logic(sold_out_list:list, url:str, tap_name:str):
    sold_out_list.append(["품절", url])
    # urls_remove(key_word, url)
    _custom_sleep(2,5)


def KassinaMart(url_file_name:str, out_file_name:str, driver: webdriver.Chrome):
    tap_name = '카시나'
    urls = urls_classification(url_file_name, tap_name, 'kasina.co.kr')
    
    time_min = _get_delay('Kasina_min')
    time_max = _get_delay('Kasina_max')
    rtn = []
    sold_out_urls = []
    error_urls = []
    shop = tap_name
    for url in urls:
        try :
            driver.get(url)
            _custom_sleep(time_min, time_max)
            #풀절로직
            temp_soup = BeautifulSoup(driver.page_source, 'html.parser')
            temp = temp_soup.find('button', class_='c-button__dimmed')
            if temp:
                if "SOLD OUT" in temp.text:
                    sold_out_logic(sold_out_urls, url, tap_name)
                    continue
            temp = temp_soup.find('button', class_='c-button__primary c-button--goapp')
            if temp:
                if "GO TO KASINA APP" in temp.text:
                    sold_out_logic(sold_out_urls, url, tap_name)
                    continue
            wait = WebDriverWait(driver, 10)
            wait.until(EC.presence_of_element_located((By.CLASS_NAME, 'c-flag__item')))
            wait.until(EC.presence_of_element_located((By.CLASS_NAME, 'dot-list')))
            wait.until(EC.presence_of_element_located((By.CLASS_NAME, 'dtl-price__discount')))
            # 로딩을 위한 대기명령
            soup = BeautifulSoup(driver.page_source, 'html.parser')
            brand = soup.find('span', class_='c-flag__item').text


            style_code = get_style_code(soup)
            cost = driver.find_element(By.CLASS_NAME, 'dtl-price__discount').find_element(By.TAG_NAME, 'strong').text.replace(',', '').replace('￦', '')
            if '%' in cost:
                cost = driver.find_element(By.CLASS_NAME, 'dtl-price__discount').find_elements(By.TAG_NAME, 'strong')[-1].text.replace('%', '').replace(',', '').replace('￦', '')

            options = []
            option_list_element = driver.find_elements(By.CLASS_NAME, 'c-chip')
            for option in option_list_element:
                if option.get_attribute('disabled') is None:
                    options.append(option.get_attribute('id'))
            rtn.append([brand, style_code, cost, shop, url] + options)
        except:
            error_urls.append(["오류", url])
            continue
    _save_excel(out_file_name, rtn, tap_name)
    _save_excel(out_file_name, sold_out_urls, tap_name, sold_out=True)
    _save_excel(out_file_name, error_urls, tap_name, error=True)
    return rtn