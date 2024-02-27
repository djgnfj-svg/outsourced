from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.common.exceptions import NoSuchElementException

from login import wemakeprice_log
from util import _custom_sleep

def wemakeprice(driver: webdriver.Chrome, wemakeprice_urls):
    wemakeprice_rtn = []
    try:
        for url in wemakeprice_urls:
            if url is None:
                wemakeprice_rtn.append([None, None])
                continue
            if 'wemakeprice' not in url:
                wemakeprice_rtn.append([None, None])
                continue


            driver.get(url)
            _custom_sleep(5,6)
            #뜨는 알람 확인
            try:
                temp = driver.switch_to.alert
                temp.accept()
                wemakeprice_rtn.append(["품절", "품절"])
                continue
            except:
                pass

            W_normal_price = driver.find_element(By.CLASS_NAME, 'sale_price').text
            W_normal_price = W_normal_price.replace('원', '').replace(',', '')

            try:
                W_sale_price = driver.find_element(By.CLASS_NAME, 'cp_price').text
                W_sale_price = W_sale_price.replace('원', '').replace(',', '')
                W_sale_price = int(W_sale_price)
            except NoSuchElementException:
                W_sale_price = None

            wemakeprice_rtn.append([int(W_normal_price), W_sale_price])
    except Exception as e:
        return {"error": e, "wemakeprice_rtn": wemakeprice_rtn}
    _custom_sleep(5, 10)
    return wemakeprice_rtn
