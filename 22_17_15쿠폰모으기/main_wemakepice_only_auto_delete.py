import os
import openpyxl

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.common.exceptions import NoSuchElementException,NoAlertPresentException
from bs4 import BeautifulSoup

from util import _custom_sleep, _driver_init, _get_secrets


def is_valid_url(url):
    return url is not None and 'wemakeprice' in url

def extract_price(element):
    price = element.text.replace('원', '').replace(',', '')
    return int(price) if price.isdigit() else None

def wemakeprice(driver: webdriver.Chrome, wemakeprice_urls):
    wemakeprice_rtn = []
    current_window_handle = driver.current_window_handle
    try:
        for excel_row, url in enumerate(wemakeprice_urls):
            if not is_valid_url(url):
                continue
            driver.get(url)
            _custom_sleep(4,5)

            try:
                temp = driver.switch_to.alert
                temp.accept()
                wb = openpyxl.load_workbook('wemakepice_result.xlsx')
                ws = wb.active
                # 2,4 에 옵션명
                brand = ws.cell(excel_row+2, 3).value
                wemakeprice_rtn.append(["품절", "품절", "품절", brand])
                wb.close()
                continue
            except NoAlertPresentException:
                pass

            W_normal_price = extract_price(driver.find_element(By.CLASS_NAME, 'sale_price'))
            # 쿠폰 받기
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
            driver.find_element(By.ID, '_itemSelbox').click()
            _custom_sleep(1, 2)
            # 테스트 해야됨
            count = 1
            while True:
                try:
                    option = driver.find_element(By.XPATH, '//*[@id="_itemSelbox"]/div/div/div[2]/ul/li['+str(count)+']')
                except NoSuchElementException:
                    break
                _custom_sleep(1, 2)
                wb = openpyxl.load_workbook('wemakepice_result.xlsx')
                ws = wb.active
                # 2,4 에 옵션명
                product_option = option.find_element(By.CLASS_NAME, 'memo').text
                product_option = product_option.replace(option.find_element(By.CLASS_NAME, 'title').text, '')
                brand = ws.cell(excel_row+2, 3).value
                if  "품절" in option.text :
                    wemakeprice_rtn.append([product_option, "품절", "품절", brand])
                    count += 1
                    continue
                option.click()
                wb.close()
        
                _custom_sleep(3, 4)
                # 옵션이 있을경우
                try :
                    soup = BeautifulSoup(driver.page_source, 'html.parser')
                    if soup.find('div', {'id': '_optionSelbox', 'style': lambda value: value != 'display:none;'}):
                        driver.find_element(By.ID, '_optionSelbox').click()
                        _custom_sleep(1, 2)
                        _custom_options = driver.find_elements(By.XPATH, '//*[@id="_optionSelbox"]/div/div/div[2]/dl/dd/ul/li')
                        for _custom_option in _custom_options:
                            if "품절" in _custom_option.text:
                                continue
                            else:
                                _custom_option.click()
                                break
                        else:
                            wemakeprice_rtn.append([product_option, "품절", "품절", brand])
                            count += 1
                            continue
                        wb.close()
                        _custom_sleep(1, 2)
                except:
                    try:
                        temp = driver.switch_to.alert
                        _custom_sleep(1, 2)
                        wemakeprice_rtn.append([product_option, "품절", "품절", brand])
                        count += 1
                        temp.accept()
                        continue
                    except NoAlertPresentException:
                        pass

                # 페이지 이동
                try :
                    driver.find_element(By.CLASS_NAME, 'btn_sys.red_big_xb.buy_s').click()
                except:
                    try:
                        temp = driver.switch_to.alert
                        _custom_sleep(1, 2)
                        wemakeprice_rtn.append([product_option, "품절", "품절", brand])
                        count += 1
                        temp.accept()
                        continue
                    except NoAlertPresentException:
                        pass
                _custom_sleep(3, 4)
                soup = BeautifulSoup(driver.page_source, 'html.parser')
                if soup.find('label', {'for': 'pw_info'}):
                    pw = _get_secrets('wemakeprice_pw')
                    driver.find_element(By.ID, 'pw_info').send_keys(pw)
                    _custom_sleep(1, 2)
                    driver.find_element(By.CLASS_NAME, 'btns.my_confirm_big').click()
                    _custom_sleep(3, 4)
                # 장바구니 적용
                coupons = driver.find_elements(By.XPATH, '//*[@id="couponCartExist"]/td/div')
                for coupon in coupons:
                    try:
                        coupon.find_element(By.CLASS_NAME, 'chk_radio').click()
                    except:
                        pass
                    _custom_sleep(1, 2)
                    break

                # 쿠폰적용
                q = driver.find_element(By.CLASS_NAME, 'coupon_discount')
                a = q.find_element(By.CLASS_NAME, 'btn_sys.mid_d').click()
                _custom_sleep(2, 3)
                #드라이버 스위치
                for window_handle in driver.window_handles:
                    if window_handle != current_window_handle:
                        driver.switch_to.window(window_handle)
                        break
                
                #할인 리스트
                sale_list = driver.find_elements(By.CLASS_NAME, 'info_wrap')[2:]
                for sale in sale_list:
                    try :
                        is_on = sale.find_element(By.XPATH, './ul/li[1]/div/span/label').get_attribute('class')
                    except NoSuchElementException:
                        continue
                    if is_on == 'chk_radio rdo_s':
                        sale.find_element(By.CLASS_NAME, 'chk_radio').click()
                        _custom_sleep(1, 2)
                        break
                #적용하기
                try :
                    driver.find_element(By.CLASS_NAME, 'btn_sys.red_b').click()
                    _custom_sleep(1, 2)
                except NoSuchElementException:
                    pass
                
                driver.switch_to.window(current_window_handle)

                try:
                    W_sale_price = extract_price(driver.find_element(By.ID, 'lastPrice'))
                except NoSuchElementException:
                    W_sale_price = None

                wemakeprice_rtn.append([product_option, W_normal_price, W_sale_price, brand])
                count += 1
                driver.get(url)
                _custom_sleep(4,5)
                soup = BeautifulSoup(driver.page_source, 'html.parser')
                driver.find_element(By.ID, '_itemSelbox').click()
    except Exception as e:
        return {"error": e, "wemakeprice_rtn": wemakeprice_rtn}
    return wemakeprice_rtn

def _wemakepice_save(wemakeprice_rtn):
    wb = openpyxl.load_workbook('wemakepice_result.xlsx')
    ws = wb.active

    # 2,4 부터 시작해서 APPEND
    for i, wemakeprice in enumerate(wemakeprice_rtn):
        if wemakeprice == []:
            continue
        ws.cell(i+2, 4).value = wemakeprice[0]
        ws.cell(i+2, 5).value = wemakeprice[1]
        ws.cell(i+2, 6).value = wemakeprice[2]
        ws.cell(i+2, 7).value = wemakeprice[3]
        
    wb.save('wemakepice_result.xlsx')
    wb.close()


def _get_wemekeprice_urls():
    wb = openpyxl.load_workbook('wemakepice_result.xlsx')
    ws = wb.active
    wemakeprice_urls = [ws.cell(i, 2).value for i in range(2, ws.max_row+1)]
    wb.close()
    return wemakeprice_urls

def main():
    wemakeprice_rtn = []
    wemakeprice_urls = _get_wemekeprice_urls()
    driver = _driver_init()
    try:
        wemakeprice_rtn = wemakeprice(driver, wemakeprice_urls)
        if "error" in wemakeprice_rtn:
            raise Exception(f"Error: {wemakeprice_rtn['error']}, Result: {wemakeprice_rtn['wemakeprice_rtn']}")
    except Exception as e:
        if isinstance(wemakeprice_rtn, dict) and 'wemakeprice_rtn' in wemakeprice_rtn:
            wemakeprice_rtn = wemakeprice_rtn['wemakeprice_rtn']
        _wemakepice_save(wemakeprice_rtn)
        driver.quit()
        os.system('msg * "작업중 오류가 발생했습니다. 엑셀을 확인 하시고 다시 실행해 주세요"')
        raise e
    _wemakepice_save(wemakeprice_rtn)
    driver.quit()
    os.system('msg * "작업이 완료되었습니다."') 

if __name__ == "__main__":
    main()
    os.system('shutdown -s -t 60')


# 실행파일 만들기
# pyinstaller --onefile --noconsole main_wemakepice_only_auto_delete.py