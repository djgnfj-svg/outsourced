
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.common.exceptions import NoSuchElementException, ElementNotInteractableException
from bs4 import BeautifulSoup

from utils import clean_text, _custom_sleep
from excel_utils import get_urls_keywords
from selenium.common.exceptions import ElementClickInterceptedException

def _main_logic(driver: webdriver.Chrome):
    rtn = []

    urls, keywords = get_urls_keywords()
    try : 
        for url, keyword in zip(urls, keywords):
            if url is None:
                continue
            is_brand = False
            if "brand.naver.com" in url:
                is_brand = True
            driver.get(url)
            _custom_sleep()
            try:
                driver.find_element(By.CSS_SELECTOR, '._11xjFby3Le.N\\=a\\:tab\\.review').click()
                _custom_sleep(2,3)
                driver.find_element(By.CSS_SELECTOR, '._10_10Mjj1x.N\\=a\\:rvs\\.srecent').click()
                _custom_sleep(2,3)
            except NoSuchElementException as e:
                continue
            except ElementClickInterceptedException as e:
                continue
            new_page = 1
            while True:
                reviews = driver.find_elements(By.CLASS_NAME, 'BnwL_cs1av')
                for review in reviews:
                    outer_html = review.get_attribute('innerHTML')
                    # BeautifulSoup 객체를 생성합니다.
                    soup = BeautifulSoup(outer_html, 'html.parser')

                    star = clean_text(soup.select_one('._15NU42F3kT').text)
                    date = clean_text(soup.select_one('.iWGqB6S4Lq span._2L3vDiadT9').text)
                    product_element = soup.select_one('._2FXNMst_ak')
                    if soup.select_one('.XbGQRlzveO') is None:
                        product_comment = ''
                    else:
                        product_comment = clean_text(soup.select_one('.XbGQRlzveO').text)
                    option = clean_text(product_element.text).replace(product_comment, '')
                    content = clean_text(soup.select_one('._3z6gI4oI6l ._1kMfD5ErZ6').text)
                    rtn.append([keyword, star, date, option, product_comment, content])
                try :
                    pages = driver.find_element(By.CLASS_NAME, '_1HJarNZHiI._2UJrM31-Ry._nlog_impression_element').find_elements(By.TAG_NAME, 'a')
                except NoSuchElementException as e:
                    break
                for page in pages:
                    if page.text == str(new_page + 1):
                        page.click()
                        new_page += 1
                        _custom_sleep()
                        break
                else:
                    if is_brand:
                        try:
                            driver.find_element(By.CLASS_NAME, 'fAUKm1ewwo._2Ar8-aEUTq._nlog_click').click()
                            _custom_sleep()
                            new_page += 1
                            continue
                        except ElementNotInteractableException as e:
                            break
                    break
    except Exception as e:
        print("여기1?")
        print(e)
    return rtn