import pyperclip
import re

from bs4 import BeautifulSoup
from excel_utils import _save_excel
from utils import _custom_sleep, _get_delay, _get_secrets, urls_classification, urls_remove

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.action_chains import ActionChains
from selenium.common.exceptions import NoSuchElementException

def sold_out_logic(sold_out_urls_list:list, url:str, tap_name:str):
    sold_out_urls_list.append(["품절", url])
    # urls_remove(tap_name, url)
    _custom_sleep(2,5)

def MusinsaLogin(driver: webdriver.Chrome):
    driver.get('https://www.musinsa.com/auth/login')
    _custom_sleep(2,5)
    id = _get_secrets("musinsa_id")
    pw = _get_secrets("musinsa_pw")

    inputs = driver.find_elements(By.CLASS_NAME, 'login-input__input')
    for input in inputs:
        if input.get_attribute('name') == 'id':
            input.click()
            pyperclip.copy(id)
            actions = ActionChains(driver)
            actions.key_down(Keys.CONTROL).send_keys('v').key_up(Keys.CONTROL).perform()
        elif input.get_attribute('name') == 'pw':
            input.click()
            pyperclip.copy(pw)
            actions = ActionChains(driver)
            actions.key_down(Keys.CONTROL).send_keys('v').key_up(Keys.CONTROL).perform()

    driver.find_element(By.CLASS_NAME, 'login-button__item.login-button__item--black').click()
    _custom_sleep(4,5)
        
def text_temp(text):
    text = text.replace('옵션 선택', '').replace('\n', ',')
    text = text.replace('(품절)', '')
    text = text.replace('(마지막 1개)', '')
    text = re.sub(r'\(\d+개 남음\)', '', text)  # (숫자개 남음) 패턴 제거
    text = text.replace('====> APP에서 재입고 알림 받기', '')
    
    return text

def MusinsaMart(url_file_name:str, out_file_name:str, driver: webdriver.Chrome):
    tap_name = '무신사'
    urls = urls_classification(url_file_name, tap_name, 'https://www.musinsa.com/app/')
    if urls != []:
        MusinsaLogin(driver)

    time_min = _get_delay('Musinsa_min')
    time_max = _get_delay('Musinsa_max')
    rtn = []
    sold_out_urls = []
    error_urls = []
    shop = tap_name
    for url in urls:
        try :
            driver.get(url)
            _custom_sleep(time_min, time_max)
            

            #품절로직
            temp_soup = BeautifulSoup(driver.page_source, 'html.parser')
            temp = temp_soup.find('a', class_='product-detail__sc-l8f2ek-2 jgXXsp')
            if temp:
                sold_out_logic(sold_out_urls, url, tap_name)
                continue
            temp = temp_soup.find('button', class_='product-detail__sc-l8f2ek-2 jgXXsp')
            if temp:
                sold_out_logic(sold_out_urls, url, tap_name)
                continue

            #기다리는 로직
            wait = WebDriverWait(driver, 10)
            wait.until(EC.presence_of_element_located((By.CLASS_NAME, 'product-detail__sc-achptn-9.dEnNme')))
            wait.until(EC.presence_of_element_located((By.CLASS_NAME, 'product-detail__sc-1klhlce-3.fitNPd')))
            # try:
            #     wait.until(EC.presence_of_element_located((By.CLASS_NAME, 'product-detail__sc-1p1ulhg-7.kijFAA')))
            # except:
            #     pass
            # 스크래핑 로직
            soup = BeautifulSoup(driver.page_source, 'html.parser')
            brand = soup.find('a', class_='product-detail__sc-achptn-9 dEnNme').text
            style_code = soup.find('h3', class_='product-detail__sc-1klhlce-3 fitNPd').text
            style_code = style_code.split('/')[-1].replace(' ', '')
            try:
                cost = soup.find('span', class_='product-detail__sc-1p1ulhg-7 kijFAA').text
            except AttributeError:
                cost = soup.find('span', class_='product-detail__sc-1p1ulhg-7 iyOTFo').text
            cost = cost.replace(',', '').replace('원', '').replace(' ', '').split('~')[0]


            #예외처리
            options = []
            sizes = driver.find_elements(By.CLASS_NAME, 'product-detail__sc-1d13nsy-1.bCOoZr')
            if sizes == []:
                continue
            if len(sizes) == 1:
                sizes = sizes[-1]
                all_options  = sizes.find_elements(By.TAG_NAME, 'option')
                for option in all_options:
                    if (option.text != '옵션 선택') and ('품절' not in option.text or '품절임박' in option.text):
                        options.append(text_temp(option.text))
                rtn.append([brand, style_code, cost, shop, url] + options)
            elif len(sizes) == 2:
                one_size = sizes[0].find_elements(By.TAG_NAME, 'option')
                for model_option in one_size:
                    if (model_option.text != '옵션 선택') and ('품절' not in model_option.text or '품절임박' in model_option.text):
                        model_option.click()
                        _custom_sleep(2,4)
                        sizes = driver.find_elements(By.CLASS_NAME, 'product-detail__sc-1d13nsy-1.bCOoZr')
                    else :
                        continue
                    options = []
                    sizes = sizes[-1]
                    all_options  = sizes.find_elements(By.TAG_NAME, 'option')
                    for option in all_options:
                        if (option.text != '옵션 선택') and ('품절' not in option.text or '품절임박' in option.text):
                            options.append(text_temp(option.text))

                    rtn.append([brand+"-"+model_option.text, style_code, cost, shop, url] + options)
        except:
            error_urls.append(["오류", url])
            continue
    _save_excel(out_file_name, rtn, tap_name)
    _save_excel(out_file_name, sold_out_urls, tap_name, sold_out=True)
    _save_excel(out_file_name, error_urls, tap_name, error=True)
    return rtn