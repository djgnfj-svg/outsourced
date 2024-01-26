import json
import random
import time
import os
from io import BytesIO

import pandas as pd
import requests
from PIL import Image as PILImage
from openpyxl import Workbook
from openpyxl.drawing.image import Image as OpenpyxlImage
from selenium import webdriver
from selenium.webdriver import ActionChains
from selenium.common.exceptions import NoSuchElementException
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from selenium.common.exceptions import SessionNotCreatedException, InvalidArgumentException
def get_secrets(name):
    with open('user.json', 'r', encoding='utf-8') as f:
        token = json.load(f)[name]
    return token

def custom_sleep(min=2, max=3):
    time.sleep(random.uniform(min, max))
    
# 드라이버 초기화 (드라이버가 안켜지거나, 이미 켜져있거나, user.json이 잘못되어있거나)
def driver_init():
    try:
        user_data = get_secrets('Chrome')

        options = Options()
        options.add_argument(f"--user-data-dir={user_data}")
        options.add_experimental_option('excludeSwitches', ['enable-automation'])
        

        current_directory = os.path.dirname(os.path.abspath(__file__))
        chrome_driver_path = os.path.join(current_directory, 'chromedriver.exe')
        service = Service(executable_path=chrome_driver_path)
        driver = webdriver.Chrome(service=service, options=options)
        driver.maximize_window()

        driver.get("https://buyertrade.taobao.com/trade/itemlist/list_bought_items.htm")
        driver.implicitly_wait(10)
    except SessionNotCreatedException:
        raise SessionNotCreatedException
    except KeyError:
        raise KeyError
    except InvalidArgumentException:
        raise InvalidArgumentException
    return driver

def driver_login(driver):
    try :
        driver.find_element(By.CLASS_NAME, 'iconfont.icon-password').click()
        custom_sleep()
    except :
        pass
    
    try :
        driver.find_element(By.XPATH, '//*[@id="fm-login-id"]').clear()
        driver.find_element(By.XPATH, '//*[@id="fm-login-id"]').send_keys(get_secrets('ID'))
        custom_sleep()

        driver.find_element(By.XPATH, '//*[@id="fm-login-password"]').clear()
        driver.find_element(By.XPATH, '//*[@id="fm-login-password"]').send_keys(get_secrets('PW'))
        custom_sleep()
        driver.find_element(By.CLASS_NAME, 'fm-button.fm-submit.password-login').click()
        custom_sleep(5,7)
    except NoSuchElementException:
        pass

    try :
        driver.find_element(By.ID, 'nc_1_n1z')
        return driver, True
    except Exception as e:
        pass

    return driver, False

def search_taobao(driver, product_name, seller_name, start_date, end_date,
                      order_type, trans_status, review_status, after_sale_service):

    driver.find_element(By.XPATH, '//*[@id="tp-bought-root"]/form/div[1]/button[2]').click()
    custom_sleep()    
    #TODO : 상품명 입력
    if product_name != "":
        driver.find_element(By.CLASS_NAME, 'search-mod__order-search-input___29Ui1').send_keys(product_name)
    if seller_name != "":
        driver.find_element(By.CLASS_NAME, 'field-input-mod__input___Iwb6D search-mod__select-input___35Np6').send_keys(seller_name)
        pass
    
    #시작날짜
    driver.find_element(By.XPATH, '//*[@id="tp-bought-root"]/form/div[2]/div[1]/div[2]/input[1]').click()
    custom_sleep()
    driver.find_element(By.XPATH, '//*[@id="list-bought-items"]/div[6]/div/div/div/div[1]/input').send_keys(start_date)
    custom_sleep()


    #주문종류 선택
    driver.find_element(By.XPATH, '//*[@id="tp-bought-root"]/form/div[2]/div[1]/div[1]/label/span[2]/span/span[1]').click()
    custom_sleep()
    driver.find_element(By.XPATH, f'//*[@id="list-bought-items"]/div[7]/div/div/div/ul/li[{order_type}]').click()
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

    #끝날짜
    driver.find_element(By.XPATH, '//*[@id="tp-bought-root"]/form/div[2]/div[1]/div[2]/input[2]').click()
    custom_sleep()
    driver.find_element(By.CLASS_NAME, 'rc-calendar-input').send_keys(end_date)

    #검색버튼 클릭
    driver.find_element(By.XPATH, '//*[@id="tp-bought-root"]/form/div[2]/div[3]/button').click()
    custom_sleep()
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
    
def excel_save(results, log):
    def download_image(url):
        headers = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) \
                AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'}
        try:
            response = requests.get(url, headers=headers, timeout=5)
        except requests.Timeout:
            return None
        except requests.exceptions.InvalidURL:
            return None
        except Exception as e:
            print(e)
            return None
        custom_sleep(1,2)
        if response.status_code == 200:
            return PILImage.open(BytesIO(response.content))
        else:
            return None
        
    def get_col_width_row_height(img_width, img_height):
        col_width = img_width*63.2/504.19    
        row_height = img_height*225.35/298.96    
        return (col_width, row_height)
    
    new_results = []
    for row in results:
        img_link = row[-2]
        img = download_image(img_link)
        new_results.append([img, *row])
        log.clear()
        log.setText(f"{len(new_results)}/{len(results)} 이미지 다운로드 완료")

    # 새로운 데이터 프레임 생성
    df = pd.DataFrame(new_results, columns=['img', 'order_number', 'title', 'cost', 'item_link', 'img_link', 'invoice_number'])

    # Excel 파일에 저장
    workbook = Workbook()
    sheet = workbook.active
    sheet.append(['이미지', '주문번호', '제목', '금액', '상품링크주소', '이미지 링크주소', '운송장번호'])

    # 이미지와 데이터 추가
    total_rows = len(df)
    for index, row in df.iterrows():
        img = row['img']
        img_path = f"temp_img_{index}.png"
        if img:
            img.save(img_path)
            img = OpenpyxlImage(img_path)
            sheet.add_image(img, f'A{index+2}')
        else :
            pass
        sheet.append([""] + row[1:].tolist())
        log.clear()
        log.setText(f"{index+1}/{total_rows} 데이터 입력 완료")

    
    # 엑셀 서식
    #가운데 맞춤
    for cell in sheet['A']: 
        cell.alignment = cell.alignment.copy(horizontal='center', vertical='center', wrap_text=True)
    for cell in sheet['B']:
        cell.alignment = cell.alignment.copy(horizontal='center', vertical='center', wrap_text=True)
    for cell in sheet['C']:
        cell.alignment = cell.alignment.copy(horizontal='center', vertical='center', wrap_text=True)
    for cell in sheet['D']:
        cell.alignment = cell.alignment.copy(horizontal='center', vertical='center', wrap_text=True)
    for cell in sheet['E']:
        cell.alignment = cell.alignment.copy(horizontal='center', vertical='center', wrap_text=True)
    for cell in sheet['F']:
        cell.alignment = cell.alignment.copy(horizontal='center', vertical='center', wrap_text=True)
    for cell in sheet['G']:
        cell.alignment = cell.alignment.copy(horizontal='center', vertical='center', wrap_text=True)
    col_width, row_height = get_col_width_row_height(img.width, img.height)
    
    # 엑셀 지덩 즐비끔 
    sheet.column_dimensions['A'].width = col_width
    sheet.column_dimensions['B'].width = 20
    sheet.column_dimensions['C'].width = 50
    sheet.column_dimensions['D'].width = 10
    sheet.column_dimensions['E'].width = 15
    sheet.column_dimensions['F'].width = 15
    sheet.column_dimensions['G'].width = 20
    
    # 모든 행의 높이를 동일하게 설정
    def set_row_heights(sheet, height):
        for row in sheet.iter_rows():
            row_number = row[0].row
            sheet.row_dimensions[row_number].height = height
            sheet.row_dimensions[row_number].wrap_text = True

    set_row_heights(sheet, row_height)

    
    # Excel 파일 저장
    log.clear()
    log.setText("저장시작 이미지 파일 삭제중")
    workbook.save("updated_result.xlsx")
    workbook.close()

    # 이미지 파일 삭제는 모든 이미지 추가 후에 수행
    for index in range(len(df)):
        try :
            os.remove(f"temp_img_{index}.png")
        except :
            pass
    log.clear()
    log.setText("저장완료")

def process_element(element, driver):
    result = []
    # 주문 번호 추출
    order_number = element.find_element(By.XPATH, 'tbody[1]/tr/td[1]/span/span[3]').text

    # 각 구매 항목에 대한 정보 추출
    try :
        invoice_btn = element.find_element(By.ID, 'viewLogistic')
        invoice_btn.click()
        custom_sleep(1,2)
        driver.switch_to.window(driver.window_handles[1])
        
        custom_sleep(4,7)
        wait = WebDriverWait(driver, 10)  # 10초 동안 기다립니다.
        invoice_number = wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="root"]/div[2]/div/div[3]/div[1]/div[1]/span[2]'))).text
        driver.close()
        driver.switch_to.window(driver.window_handles[0])
        custom_sleep(2,4)

    except NoSuchElementException:
        invoice_number = "운송장번호 없음"


    buy_items = element.find_elements(By.XPATH, 'tbody[2]/tr')
    for item in buy_items:
        # 제목 추출
        title = item.find_element(By.XPATH, 'td[1]/div/div[2]/p[1]/a[1]/span[2]').text
        try:
            sub_title = item.find_element(By.XPATH, 'td[1]/div/div[2]/p[2]').text
            title = title + "\n" + sub_title
        except:
            pass
        # 항목 링크 추출
        item_link = item.find_element(By.XPATH, 'td[1]/div/div[2]/p[1]/a[1]').get_attribute('href')

        # 비용 추출
        try:
            cost = item.find_element(By.XPATH, 'td[2]/div/p[2]/span[2]').text
        except:
            cost = item.find_element(By.XPATH, 'td[2]/div/p/span[2]').text
        
        # 이미지 링크 추출
        try:
            img_link = item.find_element(By.XPATH, 'td[1]/div/div[1]/a/img').get_attribute('src')

        except:
            img_link = "이미지 없음"

        result.append([order_number, title, cost, item_link, img_link, invoice_number])
    print(result)
    return result

#get_산거리스
def get_buylist(driver, log, base_count):
    elements = driver.find_elements(By.XPATH, '//*[@id="tp-bought-root"]/div/div/table')
    
    # 각 element에 대해 process_element 함수를 순차적으로 실행합니다.
    all_results = []
    for i, element in enumerate(reversed(elements)):
        log.clear()
        log.setText(f"현재까지 {base_count + i} 데이터 완료")
        result = process_element(element, driver)
        all_results.extend(result)

    #중간 저장 하려면 여기서 해야함
    return all_results

def get_buylist_next_page(driver):
    try:
        next_page = driver.find_element(By.CLASS_NAME, 'pagination-disabled.pagination-next')
        is_end = True
    except NoSuchElementException:
        next_page = driver.find_element(By.CLASS_NAME, 'pagination-next')
        next_page.click()
        is_end = False
    custom_sleep(5,7)
    
    return is_end