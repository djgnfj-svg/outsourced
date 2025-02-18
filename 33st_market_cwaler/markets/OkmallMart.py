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

def sold_out_logic(sold_out_list:list, url:str, tap_name:str):
    sold_out_list.append(["품절", url])
    # urls_remove(tap_name, url)
    _custom_sleep(2,5)

def OkmallLogin(driver: webdriver.Chrome):
    driver.get('https://www.okmall.com/members/login')
    _custom_sleep(2,5)
    id = _get_secrets("okmall_id")
    pw = _get_secrets("okmall_pw")

    driver.find_element(By.XPATH, '//*[@id="login_main"]/div[1]/input').click()
    pyperclip.copy(id)
    actions = ActionChains(driver)
    actions.key_down(Keys.CONTROL).send_keys('v').key_up(Keys.CONTROL).perform()

    driver.find_element(By.XPATH, '//*[@id="loginPassword"]').click()
    pyperclip.copy(pw)
    actions = ActionChains(driver)
    actions.key_down(Keys.CONTROL).send_keys('v').key_up(Keys.CONTROL).perform()

    driver.find_element(By.XPATH, '//*[@id="login_main"]/button').click()
    _custom_sleep(4,5)
        
def text_temp(text:str):
    text = text.replace('옵션 선택', '').replace('\n', ',')
    text = text.replace('㎜', '')
    text = text.replace('mm', '')
    text = text.replace('(품절)', '')
    text = text.replace('(마지막 1개)', '')
    text = re.sub(r'\(\d+개 남음\)', '', text)  # (숫자개 남음) 패턴 제거
    text = text.replace('====> APP에서 재입고 알림 받기', '')
    
    return text

def OkmallMart(url_file_name:str, out_file_name:str, driver: webdriver.Chrome):
    tap_name = '오케이몰'
    urls = urls_classification(url_file_name, tap_name, 'https://www.okmall.com/products/')
    if urls != []:
        OkmallLogin(driver)

    time_min = _get_delay('Okmall_min')
    time_max = _get_delay('Okmall_max')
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
            temp = temp_soup.find('img', {'src': 'https://okst.okmall.com/OKmall/PC/ProductView/bx_soldout_rb2.jpg'})
            if temp:
                sold_out_logic(sold_out_urls, url, tap_name)
                continue

            #기다리는 로직
            wait = WebDriverWait(driver, 10)
            wait.until(EC.presence_of_element_located((By.CLASS_NAME, 'brand_tit')))
            wait.until(EC.presence_of_element_located((By.CLASS_NAME, 'price')))

            # 스크래핑 로직
            soup = BeautifulSoup(driver.page_source, 'html.parser')
            brand = soup.find('span', class_='brand_tit').text

            scripts = soup.find_all('script')
            product_name = None
            for script in scripts:
                if script.string and "var ProductName" in script.string:
                    lines = script.string.split('\n')
                    for line in lines:
                        if "var ProductName" in line:
                            # 변수명과 값을 분리하고, 필요 없는 공백 및 따옴표를 제거합니다.
                            product_name = line.split('=')[1].strip().strip('",;')
                            product_name = re.sub(r'[가-힣()]', '', product_name)
                            break
                if product_name:
                    break

            style_code = product_name
            cost = driver.find_element(By.CLASS_NAME, 'last_price').find_element(By.CLASS_NAME, 'price').text
            cost = cost.replace(',', '').replace('원', '').replace(' ', '').split('~')[0]


            #예외처리
            rtn_options = []
            driver.find_element(By.CLASS_NAME, 'prd_opts_sel').click()
            
            all_options  = driver.find_elements(By.NAME, 'selectOption')
            for option in all_options:
                rtn_options.append(text_temp(option.find_elements(By.CLASS_NAME, 't_center')[1].text))
            rtn.append([brand, style_code, cost, shop, url] + rtn_options)
        except:
            error_urls.append(["오류", url])
            continue
    _save_excel(out_file_name, rtn, tap_name)
    _save_excel(out_file_name, sold_out_urls, tap_name, sold_out=True)
    _save_excel(out_file_name, error_urls, tap_name, error=True)
    return rtn