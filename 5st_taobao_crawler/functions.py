import json
import random
import time
import pandas as pd

from PySide6.QtWidgets import QApplication, QMainWindow
from PySide6.QtCore import QDate
from openpyxl import load_workbook

from ui import Ui_MainWindow

# Selenium
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.common.exceptions import NoSuchElementException

def get_secrets(name):
    with open('user.json', 'r', encoding='utf-8') as f:
        token = json.load(f)[name]
    return token

def custom_sleep(min=2, max=3):
    time.sleep(random.uniform(min, max))
    
def driver_init():
    options = Options()

    user_data = r"C:\Users\djgnf\AppData\Local\Google\Chrome\User Data"
    options.add_argument(f"--user-data-dir={user_data}")
    driver = webdriver.Chrome(options=options)
    driver.maximize_window()
    driver.get("https://buyertrade.taobao.com/trade/itemlist/list_bought_items.htm")
    driver.implicitly_wait(10)
    

    driver.find_element(By.XPATH, '//*[@id="fm-login-id"]').send_keys(get_secrets('ID'))
    custom_sleep()
    driver.find_element(By.XPATH, '//*[@id="fm-login-password"]').send_keys(get_secrets('PW'))
    custom_sleep()
    driver.find_element(By.CLASS_NAME, 'fm-button.fm-submit.password-login').click()
    custom_sleep(7,10)
        
    # TODO : 로봇테스트 예외처리(아마 유저에게 알리는 방향으로 갈듯)
    try :
        is_robot = driver.find_element(By.CLASS_NAME, 'nc-lang-cnt')
    except :
        is_robot = None

    if is_robot != None:
        pass

    driver.find_element(By.XPATH, '//*[@id="tp-bought-root"]/form/div[1]/button[2]').click()
    time.sleep(3)
            
    return driver

def driver_login(driver):
    driver.find_element(By.XPATH, '//*[@id="fm-login-id"]').send_keys(get_secrets('ID'))
    custom_sleep()
    driver.find_element(By.XPATH, '//*[@id="fm-login-password"]').send_keys(get_secrets('PW'))
    custom_sleep()
    driver.find_element(By.CLASS_NAME, 'fm-button.fm-submit.password-login').click()
    custom_sleep(7,10)
        
    # TODO : 로봇테스트 예외처리(아마 유저에게 알리는 방향으로 갈듯)
    try :
        is_robot = driver.find_element(By.CLASS_NAME, 'nc-lang-cnt')
    except :
        is_robot = None

    if is_robot != None:
        pass

    driver.find_element(By.XPATH, '//*[@id="tp-bought-root"]/form/div[1]/button[2]').click()
    custom_sleep()
    return driver

def search_taobao(driver, product_name, seller_name, start_date, end_date,
                      order_type, trans_status, review_status, after_sale_service):
    
    #상품명 입력
    if product_name != "":
        pass
    if seller_name != "":
        pass

    #날짜 입력 (나이스 입력된다.)
    driver.find_element(By.XPATH, '//*[@id="tp-bought-root"]/form/div[2]/div[1]/div[2]/input[1]').click()
    custom_sleep()
    driver.find_element(By.XPATH, '//*[@id="list-bought-items"]/div[6]/div/div/div/div[1]/input').send_keys(start_date)
    custom_sleep()
    #TODO : 

    #주문종류 선택
    driver.find_element(By.XPATH, '//*[@id="tp-bought-root"]/form/div[2]/div[1]/div[1]/label/span[2]/span/span[1]').click()
    custom_sleep()
    driver.find_element(By.XPATH, 
    f'//*[@id="list-bought-items"]/div[7]/div/div/div/ul/li[{order_type}]').click()
    custom_sleep()

    #거래상태 선택
    driver.find_element(By.XPATH, '//*[@id="tp-bought-root"]/form/div[2]/div[2]/div[1]/label/span[2]/span/span[1]').click()
    custom_sleep()
    driver.find_element(By.XPATH, f'//*[@id="list-bought-items"]/div[8]/div/div/div/ul/li[{trans_status}]').click()
    custom_sleep()

    #평가상태 선택
    driver.find_element(By.XPATH, '//*[@id="tp-bought-root"]/form/div[2]/div[2]/div[2]/label/span[2]').click()
    custom_sleep()
    driver.find_element(By.XPATH, f'//*[@id="list-bought-items"]/div[9]/div/div/div/ul/li[{review_status}]').click()
    custom_sleep()

    #후속서비스 선택
    driver.find_element(By.XPATH, '//*[@id="tp-bought-root"]/form/div[2]/div[2]/div[3]/label/span[2]/span/span[1]').click()
    custom_sleep()
    driver.find_element(By.XPATH, f'//*[@id="list-bought-items"]/div[10]/div/div/div/ul/li[{after_sale_service}]').click()
    custom_sleep()

    # 끝날짜
    driver.find_element(By.XPATH, '//*[@id="tp-bought-root"]/form/div[2]/div[1]/div[2]/input[2]').click()
    custom_sleep()
    driver.find_element(By.XPATH, '//*[@id="list-bought-items"]/div[11]/div/div/div/div[1]/input').send_keys(end_date)
    custom_sleep()

    #검색버튼 클릭
    driver.find_element(By.XPATH, '//*[@id="tp-bought-root"]/form/div[2]/div[3]/button').click()
    return driver

def order_type_sellect(text):
    if text == "전체":
        return 1
    elif text == "항공권 주문":
        return 2
    elif text == "디지털 주문":
        return 3
    elif text == "제품저정관리명령":
        return 4
    elif text == "온라인 게임 주문":
        return 5
    elif text == "호텔 주문":
        return 6
    elif text == "보험 주문":
        return 7
    elif text == "기업 구매 주문":
        return 8
    
def trans_status_sellect(text):
    if text == "전체":
        return 1
    elif text == "내 평가가 필요해":
        return 2
    elif text == "나는 평가했다.":
        return 3
    elif text == "상대방이 댓글을 달았내요":
        return 4
    elif text == "양측 모두 의견을 밝혔습니다.":
        return 5
    
def review_status_sellect(text):
    if text == "전체":
        return 1
    elif text == "구매자의 결제를 기다리는 중":
        return 2
    elif text == "결제 확인 중":
        return 3
    elif text == "구매자가 지불했습니다.":
        return 4
    elif text == "판매자가 배송함":
        return 5
    elif text == "거래성공":
        return 6
    elif text == "거래종료":
        return 7
    elif text == "환불 중인 주문":
        return 8
    
def after_sale_service_sellect(text):
    if text == "전체":
        return 1
    elif text == "불평":
        return 2
    elif text == "환불":
        return 3
    

def excel_save(result):
    df = pd.DataFrame(result)
    df.to_excel("result.xlsx", index=False)
    print("저장완료")

    # result.xlsx 셀넓이 조정
    wb = load_workbook("result.xlsx")
    ws = wb.active
    ws.column_dimensions['A'].width = 20
    ws.column_dimensions['B'].width = 50
    ws.column_dimensions['C'].width = 50
    ws.column_dimensions['D'].width = 20
    ws.column_dimensions['E'].width = 50
    wb.save("result.xlsx")
    wb.close()

#get_산거리스
def get_buylist(driver):
    result = []
    while True:
        try :
            elements = driver.find_elements(By.XPATH, '//*[@id="tp-bought-root"]/div/div/table')
            for element in elements:
                # 구매갯수
                buy_count = element.find_elements(By.XPATH, 'tbody[2]/tr')
                order_number = element.find_element(By.XPATH, 'tbody[1]/tr/td[1]/span/span[3]').text
                for thing in buy_count:
                    title = thing.find_element(By.XPATH, f'td[1]/div/div[2]/p[1]/a[1]/span[2]').text
                    item_link = thing.find_element(By.XPATH, f'td[1]/div/div[2]/p[1]/a[1]').get_attribute('href')
                    try :
                        cost = thing.find_element(By.XPATH, f'td[2]/div/p[2]/span[2]').text
                    except:
                        cost = thing.find_element(By.XPATH, f'td[2]/div/p/span[2]').text

                    img_link = thing.find_element(By.XPATH, f'td[1]/div/div[1]/a/img').get_attribute('src')
                    result.append([order_number, title, item_link, cost, img_link])
                    time.sleep(1)
        except :
            break
        try:
            next_page = driver.find_element(By.CLASS_NAME, 'pagination-disabled.pagination-next')
            break
        except NoSuchElementException:
            next_page = driver.find_element(By.CLASS_NAME, 'pagination-next')
            next_page.click()
        time.sleep(5)
    return result