import requests

from bs4 import BeautifulSoup
from drvier_utils import _driver_init
from excel_utils import _save_excel
from utils import _custom_sleep, _get_delay, urls_classification, urls_remove

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
def sold_out_logic(sold_out_list:list, url:str, tap_name:str):
    sold_out_list.append(["품절", url])
    # urls_remove(tap_name, url)
    _custom_sleep(2,5)

def OnTheSpotMart(url_file_name:str, out_file_name:str, driver: webdriver.Chrome):
    tap_name = '온더스팟'
    urls = urls_classification(url_file_name, tap_name, 'onthespot.co.k')

    time_min = _get_delay('OnTheSpot_min')
    time_max = _get_delay('OnTheSpot_max')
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
            temp = temp_soup.find('p', class_='pictogram-text size-3 text-medium')
            if temp:
                if "페이지를 찾을 수 없습니다" in temp.text:
                    sold_out_logic(sold_out_urls, url, tap_name)
                    continue
            temp = temp_soup.find('div', class_='btn-wrap col-1')
            if temp:
                if "SOLD OUT" in temp.text:
                    sold_out_logic(sold_out_urls, url, tap_name)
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
    _save_excel(out_file_name, rtn, tap_name)
    _save_excel(out_file_name, sold_out_urls, tap_name, sold_out=True)
    _save_excel(out_file_name, error_urls, tap_name, error=True)
    return rtn