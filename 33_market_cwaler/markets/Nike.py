import requests

from bs4 import BeautifulSoup
from drvier_utils import _driver_init
from excel_utils import _save_excel
from utils import _custom_sleep, urls_classification, urls_remove, _get_delay

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def Nike(url_file_name:str, out_file_name:str, driver: webdriver.Chrome):
    tap_name = 'Nike'
    
    abc_urls = urls_classification(url_file_name, tap_name, 'www.nike.com')

    time_min = _get_delay('Nike_min')
    time_max = _get_delay('Nike_max')
    shop = 'Nike'

    rtn = []
    sold_out_rtn = []
    error_urls = []
    for url in abc_urls:
        try :
            driver.get(url)
            _custom_sleep(time_min, time_max)
            
            temp_soup = BeautifulSoup(driver.page_source, 'html.parser')
            # temp = temp_soup.find('p', class_='pictogram-text size-3 text-medium')
            # if temp:
            #     sold_out_rtn.append(["품절", url])
            #     # urls_remove(tap_name, url)
            #     continue
            # temp = temp_soup.find('div', class_='btn-wrap col1')
            # if temp:
            #     if "SOLD" in temp.text:
            #         sold_out_rtn.append(["품절", url])
            #         # urls_remove(tap_name, url)
            #         continue
            # 로딩을 위한 대기명령
            soup = BeautifulSoup(driver.page_source, 'html.parser')
            area = soup.find('div', class_='prl0-sm mb8-sm')

            brand = area.find('h1', class_='headline-2 css-16cqcdq').text.split(' ')[0]
            cost = area.find('div', class_='product-price__wrapper css-13hq5b3').text.replace(',', '').replace('원', '')
            if "할인" in cost:
                cost = cost.split(' ')[0]
            style_code = soup.find('li', class_='description-preview__style-color ncss-li').text.replace('스타일 코드: ', '')

            options = []
            option_list_element = soup.find('div', class_='mt2-sm css-hzulvp').find_all('div')
            for option in option_list_element:
                print(option.find("input"))
                print(option.find("input").attrs)
                if 'disabled' not in option.find("input").attrs:
                    options.append(option.text.replace("사이즈", "").strip())
            rtn.append([brand, style_code, cost, shop, url] + options)
        except:
            error_urls.append(["오류", url])
            continue
    _save_excel(out_file_name, rtn, tap_name)
    _save_excel(out_file_name, sold_out_rtn, tap_name, sold_out=True)
    _save_excel(out_file_name, error_urls, tap_name, error=True)
    return rtn