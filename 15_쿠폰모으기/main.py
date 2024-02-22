import openpyxl

from selenium import webdriver
from selenium.webdriver.common.by import By

from bs4 import BeautifulSoup

from login import lotte_log, gmarket_log
from util import _custom_sleep, _get_secrets
from save import _save_excel

'''
4. 데이터 가져오기 목
5. 엑셀에 저장하기 금
'''

def _driver_init():
    user_data = _get_secrets('Chrome')
    options = webdriver.ChromeOptions()
    options.add_argument("disable-gpu")
    options.add_argument(f"--user-data-dir={user_data}")

    options.add_experimental_option("excludeSwitches", ["enable-logging"])
    options.add_experimental_option('excludeSwitches', ['enable-automation'])
    options.add_experimental_option("detach", True)

    driver = webdriver.Chrome(options=options)
    driver.implicitly_wait(8)
    driver.maximize_window()
    return driver

def lotte(driver: webdriver.Chrome, lotte_urls):
    # lotte_log(driver)
    
    lotte_rtn = []
    for url in lotte_urls:
        if url is None:
            continue
        if 'lotteon' not in url:
            continue
        driver.get(url)
        _custom_sleep(3,4)
        L_normal_price = driver.find_element(By.CLASS_NAME, 'pd-price__info--number.originPrice').text
        # 할인가
        L_sale_price = driver.find_element(By.XPATH, '//*[@id="stickyTopParent"]/div[2]/section[2]/div/dl[2]/dd/strong').text

        driver.find_element(By.XPATH, '//*[@id="stickyTopParent"]/div[2]/section[3]/div/button').click()
        _custom_sleep(4,5)

        # modal
        modal = driver.find_element(By.CLASS_NAME, 'v--modal-box.popRound')
        sections = modal.find_elements(By.XPATH, '//*[@id="modals-container"]/div/div/div[2]/div/div[1]/section')[1:]
        for section in sections:
            bs4 = BeautifulSoup(section.get_attribute('innerHTML'), 'html.parser')
            title = bs4.select_one('.couponPackTitle')
            if title is not None and '상품쿠폰' in title.text:
                coupons = section.find_elements(By.CLASS_NAME, 'couponPackItem')
                for coupon in coupons:
                    bs4 = BeautifulSoup(coupon.get_attribute('innerHTML'), 'html.parser')
                    is_title = bs4.select_one('.descSub')
                    if is_title is None:
                        temp = coupons.find_element(By.CLASS_NAME, 'title').text
                        if '롯데ON 즉시할인' in temp:
                            temp.replace('롯데ON 즉시할인', '')
                            l1_price = temp
                            l1_min_price = None
                            l1_max_price = None
                        else:
                            # 전부 없음
                            l1_price = None
                            l1_min_price = None
                            l1_max_price = None
                    else:
                        temp = coupons.find_element(By.CLASS_NAME, 'descSub').text
                        temp = temp.split('매,')
                        #최소금액, price 나누기
                        l1_price = temp[0].split('%')[0]
                        l1_min_price = temp[0].split('%')[1].split('원')[0]
                        #최대금액
                        l1_max_price = temp[1].split('원')[0].replace('최대', '')
            elif title is not None and '회원' in title.text:
                pass
            else:
                coupons = section.find_elements(By.CLASS_NAME, 'couponPackItem')
                for coupon in coupons:
                    l2_price = coupon.find_element(By.CLASS_NAME, 'discountCost').text
                
                    text = coupon.find_element(By.CLASS_NAME, 'descSub').text
                    temp = text.split('매,')
                    l2_min_price = temp[0].split('원')[0]
                    l2_max_price = temp[1].split('원')[0].replace('최대', '')
            

        lotte_rtn.append([L_normal_price, L_sale_price, l1_price, l1_min_price, l1_max_price, l2_price, l2_min_price, l2_max_price])
        driver.find_element(By.XPATH, '//*[@id="modals-container"]/div/div/div[2]/div/button').click()
                
            

    _custom_sleep(5, 10)

def wemakeprice(driver: webdriver.Chrome, wemakeprice_urls):
    for url in wemakeprice_urls:
        if url is None:
            continue
        if 'wemakeprice' not in url:
            print("위메프 URl이 아닙니다.")
        driver.get(url)
        _custom_sleep(3,4)
        # 정상가
        W_normal_price = driver.find_element(By.CLASS_NAME, 'sale_price').text
        # 할인가
        W_sale_price = driver.find_element(By.CLASS_NAME, 'cp_price').text
        
        #쿠폰 클릭
        driver.find_element(By.ID, '_infoAreaCoupon').click()
        _custom_sleep(1,2)
        coupons = driver.find_elements(By.XPATH, '//*[@id="_infoAreaCoupon"]/div/div/div/div/ul/li')
        for coupon in coupons:
            W_coupon_type = driver.find_element(By.XPATH, './div[1]/span').text
            if W_coupon_type == '장바구니':
                temp = coupon.find_element(By.CLASS_NAME, 'discount').text
                    # 20,000원 할인 (20,100원 이상 구매시)
                # 4% 할인 , 최대 10,000원 할인 (20,000원 이상 구매시)
            elif W_coupon_type == '기본할인':
                pass
            elif W_coupon_type == '추가할인':
                pass

            
    _custom_sleep(5, 10)

def gmarket(driver: webdriver.Chrome, gmarket_urls):
    gmarket_log(driver)
    for url in gmarket_urls:
        if url is None:
            continue
        if 'gmarket' not in url:
            print("지마켓 URl이 아닙니다.")
        driver.get(url)
        _custom_sleep(3,4)
        break
    _custom_sleep(5, 10)

def main():
    driver = _driver_init()
    # 1. 엑셀 가져오기
    wb = openpyxl.load_workbook('result.xlsx')
    ws = wb.active

    # 2. 로그인
    lotte_urls = []
    for i in range(2, ws.max_row+1):
        lotte_urls.append(ws.cell(i, 3).value)
    lotte(driver, lotte_urls)

    # wemakeprice_urls = []
    # for i in range(2, ws.max_row+1):
    #     wemakeprice_urls.append(ws.cell(i, 4).value)
    # wemakeprice(driver, wemakeprice_urls)

    # gmarket_urls = []
    # gmarket_log(driver)
    # for i in range(2, ws.max_row+1):
    #     gmarket_urls.append(ws.cell(i, 5).value)
    # gmarket(driver, gmarket_urls)
    
    # _save_excel()
    driver.quit()


if __name__ == "__main__":
    main()


# 실행파일 만들기
# pyinstaller --onefile --noconsole main.py

# 실행파일 테스트
# pyinstaller --onefile --noconsole --debug=all main.py