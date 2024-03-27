import openpyxl
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.common.exceptions import NoSuchElementException,NoAlertPresentException
from bs4 import BeautifulSoup

from util import _custom_sleep, _get_secrets

def is_valid_url(url):
    return url is not None and 'wemakeprice' in url

def extract_price(element):
    price = element.text.replace('원', '').replace(',', '')
    return int(price) if price.isdigit() else None

def wemakeprice(driver: webdriver.Chrome, wemakeprice_urls):
    wemakeprice_rtn = []
    try:
        for excel_row, url in enumerate(wemakeprice_urls):
            if not is_valid_url(url):
                wemakeprice_rtn.append([None, None])
                continue
            driver.get(url)
            _custom_sleep(4,5)

            try:
                temp = driver.switch_to.alert
                temp.accept()
                wemakeprice_rtn.append(["품절", "품절"])
                continue
            except NoAlertPresentException:
                pass

            W_normal_price = extract_price(driver.find_element(By.CLASS_NAME, 'sale_price'))

            try :
                driver.find_element(By.ID, '_infoAreaCoupon').click()
                _custom_sleep(1, 2)
                driver.find_element(By.CLASS_NAME, 'btns_sys.redline_sml_s').click()
                _custom_sleep(2.5, 3)
                try:
                    temp = driver.switch_to.alert
                    _custom_sleep(1, 2)
                    temp.accept()
                except NoAlertPresentException:
                    pass
                _custom_sleep(1, 2)
                driver.find_element(By.CLASS_NAME, 'ico.close').click()
            except NoSuchElementException:
                pass

            # 옵션 선택
            soup = BeautifulSoup(driver.page_source, 'html.parser')
            if soup.find('div', {'id': '_itemSelbox'}):
                driver.find_element(By.ID, '_itemSelbox').click()
                _custom_sleep(1, 2)
                options = driver.find_elements(By.XPATH, '//*[@id="_itemSelbox"]/div/div/div[2]/ul/li')
                for option in options:
                    wb = openpyxl.load_workbook('result.xlsx')
                    ws = wb.active
                    if "품절" in option.text :
                        wemakeprice_rtn.append(["품절", "품절"])
                        continue
                    elif  ws.cell(excel_row+2, 2).value in option.text :
                        option.click()
                        break
                wb.close()
            
            _custom_sleep(3, 4)
            # 옵션이 있을경우
            soup = BeautifulSoup(driver.page_source, 'html.parser')
            if soup.find('div', {'id': '_optionSelbox', 'style': lambda value: value != 'display:none;'}):
                driver.find_element(By.ID, '_optionSelbox').click()
                _custom_sleep(1, 2)
                try:
                    driver.find_element(By.XPATH, '//*[@id="_optionSelbox"]/div/div/div[2]/dl/dd/ul/li[1]').click()
                except NoSuchElementException:
                    driver.find_element(By.XPATH, '//*[@id="_optionSelbox"]/div/div/div[2]/dl/dd/ul/li').click()
                wb.close()
                _custom_sleep(1, 2)

            # 페이지 이동
            buy_button = driver.find_element(By.CLASS_NAME, 'btn_sys.red_big_xb.buy_s')
            if 'SOLD OUT' in buy_button.text:
                wemakeprice_rtn.append(["품절", "품절"])
                continue
            buy_button.click()
            _custom_sleep(3, 4)
            soup = BeautifulSoup(driver.page_source, 'html.parser')
            if soup.find('label', {'for': 'pw_info'}):
                pw = _get_secrets('wemakeprice_pw')
                driver.find_element(By.ID, 'pw_info').send_keys(pw)
                _custom_sleep(1, 2)
                driver.find_element(By.CLASS_NAME, 'btns.my_confirm_big').click()
                _custom_sleep(3, 4)
            # 쿠폰적용
            coupons = driver.find_elements(By.XPATH, '//*[@id="couponCartExist"]/td/div')
            for coupon in coupons:
                try:
                    coupon.find_element(By.CLASS_NAME, 'chk_radio').click()
                except:
                    pass
                _custom_sleep(1, 2)
                break
            

            try:
                W_sale_price = extract_price(driver.find_element(By.ID, 'lastPrice'))
            except NoSuchElementException:
                W_sale_price = None

            wemakeprice_rtn.append([W_normal_price, W_sale_price])
    except Exception as e:
        return {"error": e, "wemakeprice_rtn": wemakeprice_rtn}
    _custom_sleep(5, 10)
    return wemakeprice_rtn
