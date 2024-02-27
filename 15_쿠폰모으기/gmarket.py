from bs4 import BeautifulSoup
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.common.exceptions import NoSuchElementException

from login import gmarket_log
from util import _custom_sleep

def gmarket(driver: webdriver.Chrome, gmarket_urls):
    gmarket_log(driver)
    gmarket_rtn = []
    try :
        for url in gmarket_urls:
            if url is None:
                gmarket_rtn.append([None, None])
                continue
            if 'gmarket' not in url:
                gmarket_rtn.append([None, None])
                continue
            driver.get(url)
            _custom_sleep(5,6)

            #판매종료 확인
            soup = BeautifulSoup(driver.page_source, 'html.parser')
            title_error = soup.find_all(attrs={'class': 'price_real text__soldout'})

            if title_error:
                gmarket_rtn.append(["품절", "품절"])
                continue    
            

            is_origin = driver.find_elements(By.XPATH, '//*[@id="itemcase_basic"]/div[1]/div')

            is_original = driver.find_element(By.XPATH, f'//*[@id="itemcase_basic"]/div[1]/div[{len(is_origin)}]/span[2]')
            soup = BeautifulSoup(is_original.get_attribute('innerHTML'), 'html.parser')
            temp = soup.select_one('.price_original')

            if temp:
                G_normal_price = driver.find_element(By.CLASS_NAME, 'price_original').text
                G_normal_price = G_normal_price.replace('원', '').replace(',', '')
            else :
                G_normal_price = driver.find_element(By.XPATH, f'//*[@id="itemcase_basic"]/div[1]/div[{len(is_origin)}]/span[2]/strong').text
                G_normal_price = G_normal_price.replace('원', '').replace(',', '')

            #TODO: 쿠폰 변경로직
            
            try:
                G_sale_price = driver.find_element(By.XPATH, f'//*[@id="itemcase_basic"]/div[1]/div[{len(is_origin)}]/span[3]/strong').text
                G_sale_price = G_sale_price.replace('원', '').replace(',', '')
                G_sale_price = int(G_sale_price)
            except NoSuchElementException:
                G_sale_price = None
            gmarket_rtn.append([int(G_normal_price), G_sale_price])
    except Exception as e:
        return {"error": e, "gmarket_rtn": gmarket_rtn}
    _custom_sleep(5, 10)
    return gmarket_rtn