from bs4 import BeautifulSoup
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.common.exceptions import NoSuchElementException

from login import lotte_log
from util import _custom_sleep

def lotte(driver: webdriver.Chrome, lotte_urls):
    lotte_log(driver)
    try :
        lotte_rtn = []
        for url in lotte_urls:
            if url is None:
                lotte_rtn.append([None, None])
                continue
            if 'lotteon' not in url:
                lotte_rtn.append([None, None])
                continue
            driver.get(url)
            _custom_sleep(5,6)

            soup = BeautifulSoup(driver.page_source, 'html.parser')
            title_error = soup.find_all(class_='titleError')     
            if title_error:
                lotte_rtn.append(['품절', '품절'])
                continue   
            try :
                L_normal_price = driver.find_element(By.CLASS_NAME, 'pd-price__info--number.originPrice').text
                L_normal_price = L_normal_price.split('\n')[1]
                L_normal_price = L_normal_price.replace(',', '')
            except NoSuchElementException:
                L_normal_price = driver.find_element(By.CLASS_NAME, 'pd-price__info--number').text
                L_normal_price = L_normal_price.split('\n')[1]
                L_normal_price = L_normal_price.replace(',', '').replace('원', '')
            
            try:
                driver.find_element(By.XPATH, '//*[@id="stickyTopParent"]/div[2]/section[3]/div/button').click()
            except NoSuchElementException:
                soup2 = BeautifulSoup(driver.page_source, 'html.parser')
                try:
                    L_sale_price = soup2.select_one('#stickyTopParent > div:nth-child(2) > section:nth-child(2) > div > dl:nth-child(2) > dd > strong').text
                    L_sale_price = L_sale_price.replace('원', '').replace(',', '')
                    L_sale_price = int(L_sale_price)
                except (AttributeError, TypeError):
                    try:
                        L_sale_price = soup2.select_one('#stickyTopParent > div:nth-child(2) > section:nth-child(2) > div > dl:nth-child(1) > dd > strong').text
                        L_sale_price = L_sale_price.replace('원', '').replace(',', '').replace('판매가', '')
                        L_sale_price = int(L_sale_price)
                    except (AttributeError, TypeError):
                        L_sale_price = None
                lotte_rtn.append([int(L_normal_price), L_sale_price])
                continue

            _custom_sleep(2,3)
            text = driver.find_element(By.XPATH, '//*[@id="promSuggestTxt"]').text
            if "완료" in text:
                pass
            else:
                driver.find_element(By.XPATH, '//*[@id="modals-container"]/div/div/div[2]/div/h2/div/div[2]/div').click()
            driver.find_element(By.XPATH, '//*[@id="modals-container"]/div/div/div[2]/div/div[3]/div/button').click()
            _custom_sleep(2,3)

            # 할인가
            try :
                L_sale_price = driver.find_element(By.XPATH, '//*[@id="stickyTopParent"]/div[2]/section[4]/div/dl[2]/dt/span').text
                L_sale_price = L_sale_price.replace('원', '').replace(',', '')
                L_sale_price = int(L_sale_price)
            except NoSuchElementException:
                soup2 = BeautifulSoup(driver.page_source, 'html.parser')
                try:
                    L_sale_price = soup2.select_one('#stickyTopParent > div:nth-child(2) > section:nth-child(2) > div > dl:nth-child(2) > dd > strong').text
                    L_sale_price = L_sale_price.replace('원', '').replace(',', '')
                    L_sale_price = int(L_sale_price)
                except (AttributeError, TypeError):
                    try:
                        L_sale_price = soup2.select_one('#stickyTopParent > div:nth-child(2) > section:nth-child(2) > div > dl:nth-child(1) > dd > strong').text
                        L_sale_price = L_sale_price.replace('원', '').replace(',', '')
                        L_sale_price = int(L_sale_price)
                    except (AttributeError, TypeError):
                        L_sale_price = None
            lotte_rtn.append([int(L_normal_price), L_sale_price])
    except Exception as e:
        return {"error": e, "lotte_rtn": lotte_rtn}
    _custom_sleep(5, 8)
    return lotte_rtn