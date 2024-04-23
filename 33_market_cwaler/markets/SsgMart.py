from bs4 import BeautifulSoup
from excel_utils import _save_excel
from utils import _custom_sleep, _get_delay, urls_classification, urls_remove

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import re
def sold_out_logic(sold_out_list:list, url:str, tap_name:str):
    sold_out_list.append(["품절", url])
    # urls_remove(tap_name, url)
    _custom_sleep(2,5)

def text_temp(text:str):
    text = text.replace('mm', '')
    text = re.sub(r'\(남은수량 \d+\)', '', text)  # (숫자개 남음) 패턴
    text = re.sub(r'\(.*\)', '', text)
    if '/' in text:
        text = text.split('/')[0]
    return text

def SsgMart(url_file_name:str, out_file_name:str, driver: webdriver.Chrome):
    tap_name = 'SSG'
    ssg_urls = urls_classification(url_file_name, tap_name, 'https://www.ssg.com/')

    time_min = _get_delay('SSG_min')
    time_max = _get_delay('SSG_max')
    rtn = []
    sold_out_urls = []
    error_urls = []
    shop = tap_name
    for url in ssg_urls:
        try :
            driver.get(url)
            _custom_sleep(time_min, time_max)
            
            #풀절로직
            try:
                driver.switch_to.alert.accept()
                sold_out_logic(sold_out_urls, url, tap_name)
                continue
            except:
                pass

            temp_soup = BeautifulSoup(driver.page_source, 'html.parser')
            temp = temp_soup.find('a', class_='cdtl_disabled cdtl_btn_soldout')
            if temp:
                sold_out_logic(sold_out_urls, url, tap_name)
                continue
            temp = temp_soup.find('a', class_='cdtl_disabled cdtl_btn_temp')
            if temp:
                sold_out_logic(sold_out_urls, url, tap_name)
                continue
            #기다리는 로직
            wait = WebDriverWait(driver, 10)
            # wait.until(EC.presence_of_element_located((By.CLASS_NAME, 'cdtl_info_link')))
            wait.until(EC.presence_of_element_located((By.CLASS_NAME, 'ssg_price')))
            # wait.until(EC.presence_of_element_located((By.CLASS_NAME, 'cdtl_model_num')))
            _custom_sleep()
            # 스크래핑 로직
            soup = BeautifulSoup(driver.page_source, 'html.parser')
            brand = soup.find('div', class_='cdtl_info_link')
            if brand == None:
                brand = "브랜드를 찾을 수 없습니다."
            else:
                brand = brand.text
            style_code = soup.find('p', class_='cdtl_model_num')
            if style_code == None:
                style_code = soup.find('p', class_='cdtl_prd_num').text.replace('상품번호 : ', '')
            else:
                style_code = style_code.text.replace('모델번호 : ', '')
            cost = driver.find_element(By.CLASS_NAME, 'ssg_price').text.replace(',', '')

            #예외처리
            options = []
            option_count = driver.find_elements(By.CLASS_NAME, 'cdtl_dl.cdtl_opt_group')
            if len(option_count) == 0:
                pass
            elif len(option_count) == 1:
                option_count[0].find_element(By.CLASS_NAME, 'cdtl_opt.clickable').click()
                sizes = option_count[0].find_elements(By.TAG_NAME, 'li')
                for size in sizes:
                    if '매진' not in size.text:
                        options.append(text_temp(size.text))
            elif len(option_count) == 2:
                option_count[0].find_element(By.CLASS_NAME, 'cdtl_opt.clickable').click()
                option_count[0].find_element(By.CLASS_NAME, 'cdtl_select_lst._drop_list').click()
                
                option_count[1].find_element(By.CLASS_NAME, 'cdtl_opt.clickable').click()
                sizes = option_count[1].find_element(By.CLASS_NAME, 'cdtl_select_lst._drop_list').find_elements(By.TAG_NAME, 'li')
                for size in sizes:
                    if '매진' not in size.text:
                        options.append(text_temp(size.text))
            rtn.append([brand, style_code, cost, shop, url] + options)
        except:
            error_urls.append(["오류", url])
            continue
    _save_excel(out_file_name, rtn, tap_name)
    _save_excel(out_file_name, sold_out_urls, tap_name, sold_out=True)
    _save_excel(out_file_name, error_urls, tap_name, error=True)
    return rtn