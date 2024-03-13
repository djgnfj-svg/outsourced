
from bs4 import BeautifulSoup

from selenium import webdriver

from selenium.webdriver.common.by import By
from selenium.common.exceptions import NoSuchElementException, NoAlertPresentException

from login import auction_log
from util import _custom_sleep, extract_price

def is_valid_url(url):
    return url is not None and 'auction' in url

def auction(driver: webdriver.Chrome, auction_urls):
    if not auction_urls:
        return []
    auction_rtn = []
    auction_log(driver)
    for url in auction_urls:
        if not is_valid_url(url):
            auction_rtn.append([None, None])
            continue
        driver.get(url)
        _custom_sleep(5,6)

        #판매종료 확인

        try:
            #kind 클릭
            soup = BeautifulSoup(driver.page_source, 'html.parser')
            kind = soup.select_one(".item_btn-confirm")
            if kind:
                driver.find_element(By.CLASS_NAME, 'item_btn-confirm').click()
                _custom_sleep(1,2)
            try :
                driver.find_element(By.CLASS_NAME, 'btn_buy').click()
            except NoSuchElementException:
                auction_rtn.append(["품절", "품절"])
                continue
            #알람이 뜨면
            try:
                temp = driver.switch_to.alert
                temp.accept()
                auction_rtn.append(["품절", "품절"])
                _custom_sleep(1,2)
                continue
            except NoAlertPresentException:
                pass

            _custom_sleep(4,5)

            #TODO : 쿠폰 변경로직
            driver.find_element(By.CLASS_NAME, 'button__coupon').click()
            _custom_sleep(1,2)
            coupon_list = driver.find_element(By.CLASS_NAME, 'list__coupon')
            first_coupon = coupon_list.find_element(By.XPATH, './li[1]')
            if '유니버스 클럽' in first_coupon.text:
                first_coupon.find_element(By.XPATH, './div/label/span[2]/span[2]/span[2]/button').click()
            _custom_sleep(0.5,1)
            driver.find_element(By.CLASS_NAME, 'button__coupon-apply').click()
            _custom_sleep(1,2)
            #현재가 할인가 확인
            A_normal_price = extract_price(driver.find_element(By.CLASS_NAME, 'text__price'))
            A_sale_price = extract_price(driver.find_element(By.CLASS_NAME, 'list-item.list__cut-price'))
            auction_rtn.append([A_normal_price, A_sale_price])
        except Exception as e:
            return {"error": e, "auction_rtn": auction_rtn}
        _custom_sleep(5, 8)
    return auction_rtn