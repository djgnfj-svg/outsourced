from bs4 import BeautifulSoup
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.common.exceptions import NoSuchElementException, NoAlertPresentException, ElementClickInterceptedException

from login import gmarket_log
from util import _custom_sleep, extract_price

def is_valid_url(url):
    return url is not None and 'gmarket' in url


def gmarket(driver: webdriver.Chrome, gmarket_urls):
    if not gmarket_urls:
        return []
    gmarket_log(driver)
    gmarket_rtn = []
    for url in gmarket_urls:
        if not is_valid_url(url):
            gmarket_rtn.append([None, None])
            continue
        driver.get(url)
        _custom_sleep(2, 3)

        try:
            temp = driver.switch_to.alert
            temp.accept()
            gmarket_rtn.append(["품절", "품절"])
            continue
        except NoAlertPresentException:
            pass

        #판매종료 확인
        soup = BeautifulSoup(driver.page_source, 'html.parser')
        title_error = soup.select_one('.price_real.text__soldout')
        if title_error:
            gmarket_rtn.append(["품절", "품절"])
            continue

        try :
            is_origin = driver.find_elements(By.XPATH, '//*[@id="itemcase_basic"]/div[1]/div')
            is_original = driver.find_element(By.XPATH, f'//*[@id="itemcase_basic"]/div[1]/div[{len(is_origin)}]/span[2]')
            soup2 = BeautifulSoup(is_original.get_attribute('innerHTML'), 'html.parser')
            temp = soup2.select_one('.price_original')

            if temp:
                G_normal_price = extract_price(driver.find_element(By.CLASS_NAME, 'price_original'))
            else :
                G_normal_price = extract_price(driver.find_element(By.XPATH, f'//*[@id="itemcase_basic"]/div[1]/div[{len(is_origin)}]/span[2]/strong'))

            #kind 클릭
            soup3 = BeautifulSoup(driver.page_source, 'html.parser')
            kind = soup3.select_one('.bt_coupoon')
            if not kind:
                driver.find_element(By.XPATH, '//*[@id="noOptionSelectDiv"]/button').click()
                _custom_sleep()
            driver.find_element(By.CLASS_NAME, 'bt_coupoon').click()
            _custom_sleep()


            #TODO: 쿠폰 변경로직
            try:
                coupon = driver.find_element(By.XPATH, '//*[@id="gCouponList"]/ul/li[1]')
            except NoSuchElementException:
                pass
            else :
                # 쿠폰이 있음
                if '유니버스클럽' in coupon.text:
                    try:
                        cancle = coupon.find_element(By.XPATH, './div[2]/span[1]/button')
                        cancle.click()
                    # 클릭할 수 없을떄
                    except :
                        pass
                else:
                    coupon.find_element(By.XPATH, './div[1]/div/label').click()
                _custom_sleep()
            driver.find_element(By.CLASS_NAME, 'button.button__apply').click()
            try:
                G_sale_price = extract_price(driver.find_element(By.CSS_SELECTOR, '#coreTotalPrice'))
            except NoSuchElementException:
                G_sale_price = None
            gmarket_rtn.append([G_normal_price, G_sale_price])
        except Exception as e:
            return {"error": e, "gmarket_rtn": gmarket_rtn}
    return gmarket_rtn