from bs4 import BeautifulSoup
from excel_utils import _save_excel
from utils import _custom_sleep, urls_classification, urls_remove

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

def sold_out_logic(sold_out_list:list, url:str, key_word:str):
    sold_out_list.append(["품절", url])
    # urls_remove(key_word, url)
    

def LotteonMart(file_name:str,sold_out_file_name:str, error_file_name:str,driver: webdriver.Chrome):
    key_word = '롯데온'
    ssg_urls = urls_classification(key_word, 'https://www.lotteon.com/')

    rtn = []
    sold_out = []
    error_urls = []
    shop = key_word
    for url in ssg_urls:
        try :
            driver.get(url)
            _custom_sleep(2,4)
            
            #풀절로직
            temp_soup = BeautifulSoup(driver.page_source, 'html.parser')
            temp = temp_soup.find('div', class_='buttonGroup col2 el')
            if temp:
                sold_out_logic(sold_out, url, key_word)
                continue
            temp = temp_soup.find('h3', class_='titleError')
            if temp:
                sold_out_logic(sold_out, url, key_word)
                continue
            temp = temp_soup.find('div', class_='buttonGroup col2')
            if temp:
                if '품절' in temp.text:
                    sold_out_logic(sold_out, url, key_word)
                    continue
            #기다리는 로직
            wait = WebDriverWait(driver, 10)
            #브랜드, 모델번호, 가격 로딩
            wait.until(EC.presence_of_element_located((By.CLASS_NAME, 'pd-widget1__product-seller-item')))
            wait.until(EC.presence_of_element_located((By.CLASS_NAME, 'essential-info__properties')))
            wait.until(EC.presence_of_element_located((By.CLASS_NAME, 'pd-price__info--number')))
            # 스크래핑 로직
            soup = BeautifulSoup(driver.page_source, 'html.parser')
            try:
                brand = soup.find('a', class_='pd-widget1__product-seller-item').text
            except:
                brand =  "브랜드를 찾지 못했습니다."
            style_code = ''
            style_code_area = soup.find('div', class_='essential-info__properties').find_all('dl')
            for _style_code in style_code_area:
                if '모델번호' in _style_code.text:
                    style_code = _style_code.text.replace('모델번호', '')
                    break
            if style_code == '':
                for _style_code in style_code_area:
                    if '상품번호' in _style_code.text:
                        style_code = _style_code.text.replace('상품번호', '')
                        break
            cost = soup.find('strong', class_='pd-price__info--number').text.replace(',', '').replace('원', '').replace('판매가', '')

            #예외처리
            # 선택형
            options = []
            result = soup.find('div', class_='optionWrap block withLabel')
            if result:
                all_options = soup.find_all('div', class_='optionWrap block withLabel')
                for option in all_options:
                    if "사이즈" in option.text:
                        main_option = option
                        break
                
                for option in main_option.find_all('li'):
                    if '품절' not in option.text or '품절임박' in option.text:
                        try:
                            options.append(option.find('span', class_='caption').text)
                        except:
                            if option['class'] != ['disabled']:
                                options.append(option.find('span', class_='labelText').text)
                rtn.append([brand, style_code, cost, shop, url] + options)
                continue
            # 블럭형
            result = soup.find('div', class_='optionWrap inline withLabel')
            if result:
                all_options = soup.find_all('div', class_='optionWrap inline withLabel')
                for option in all_options:
                    if "사이즈" in option.text:
                        main_option = option
                        break
                labels = main_option.find_all('label')
                inputs = main_option.find_all('input')
                for label, input in zip(labels, inputs):
                    if 'soldout' not in input['class']:
                        options.append(label.text)
                rtn.append([brand, style_code, cost, shop, url] + options)
                continue
        except:
            error_urls.append(["오류", url])
            continue
    _save_excel(file_name, rtn, key_word)
    _save_excel(sold_out_file_name, sold_out, key_word, sold_out=True)
    _save_excel(error_file_name, error_urls, key_word, error=True)
    return rtn