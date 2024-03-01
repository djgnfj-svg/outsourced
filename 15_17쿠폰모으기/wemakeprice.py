from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.common.exceptions import NoSuchElementException,NoAlertPresentException

from util import _custom_sleep

def is_valid_url(url):
    return url is not None and 'wemakeprice' in url

def extract_price(element):
    price = element.text.replace('원', '').replace(',', '')
    return int(price) if price.isdigit() else None

def wemakeprice(driver: webdriver.Chrome, wemakeprice_urls):
    wemakeprice_rtn = []
    try:
        for url in wemakeprice_urls:
            if not is_valid_url(url):
                wemakeprice_rtn.append([None, None])
                continue
            driver.get(url)
            _custom_sleep(5,6)

            try:
                temp = driver.switch_to.alert
                temp.accept()
                wemakeprice_rtn.append(["품절", "품절"])
                continue
            except NoAlertPresentException:
                pass

            W_normal_price = extract_price(driver.find_element(By.CLASS_NAME, 'sale_price'))
            try:
                W_sale_price = extract_price(driver.find_element(By.CLASS_NAME, 'cp_price'))
            except NoSuchElementException:
                W_sale_price = None

            wemakeprice_rtn.append([W_normal_price, W_sale_price])
    except Exception as e:
        if wemakeprice_rtn == []:
            wemakeprice_rtn.append([None, None])            
        return {"error": e, "wemakeprice_rtn": wemakeprice_rtn}
    _custom_sleep(5, 10)
    return wemakeprice_rtn
