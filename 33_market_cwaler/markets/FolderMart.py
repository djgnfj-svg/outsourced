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
    # urls_remove(key_word, url)
    _custom_sleep(2,5)

def FolderMart(url_file_name:str, out_file_name:str, driver: webdriver.Chrome):
    tap_name = "폴더"
    urls = urls_classification(url_file_name, tap_name, 'folderstyle.com')
    
    time_min = _get_delay('Folder_min')
    time_max = _get_delay('Folder_max')
    rtn = []
    sold_out_rtn = []
    error_urls = []
    shop = tap_name
    for url in urls:
        try:
            driver.get(url)
            _custom_sleep(time_min, time_max)
            #풀절로직
            temp_soup = BeautifulSoup(driver.page_source, 'html.parser')
            temp = temp_soup.find('button', class_='btn__gray')
            if temp:
                if "SOLD" in temp.text:
                    sold_out_logic(sold_out_rtn, url, tap_name)
                    continue
            wait = WebDriverWait(driver, 10)
            wait.until(EC.presence_of_element_located((By.ID, 'devBrandName')))
            wait.until(EC.presence_of_element_located((By.CLASS_NAME, 'top__info__header--title')))
            wait.until(EC.presence_of_element_located((By.CLASS_NAME, 'headquarters--discount')))
            # 로딩을 위한 대기명령
            soup = BeautifulSoup(driver.page_source, 'html.parser')
            brand = soup.find('span', id='devBrandName').text
            style_code = soup.find('h3', class_='top__info__header--title').text.split('/')[-1]
            cost = driver.find_element(By.CLASS_NAME, 'headquarters--discount').text.replace(',', '').replace('원', '')

            options = []
            driver.find_element(By.CLASS_NAME, 'custom-select__view__title').click()
            _custom_sleep()
            option_list_element = driver.find_elements(By.CLASS_NAME, 'custom-select__view__option')[1:]
            for option in option_list_element:
                if "품절" not in option.text:
                    options.append(option.text)
            rtn.append([brand, style_code, cost, shop, url] + options)
        except:
            error_urls.append(["오류", url])
            continue
    _save_excel(out_file_name, rtn, tap_name)
    _save_excel(out_file_name, sold_out_rtn, tap_name, sold_out=True)
    _save_excel(out_file_name, error_urls, tap_name, error=True)
    return rtn