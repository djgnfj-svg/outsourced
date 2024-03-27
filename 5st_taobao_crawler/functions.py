import json
import random
import time
import os
from io import BytesIO
from bs4 import BeautifulSoup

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
from selenium.common.exceptions import SessionNotCreatedException, InvalidArgumentException, ElementClickInterceptedException


def get_secrets(name):
    with open('user.json', 'r', encoding='utf-8') as f:
        token = json.load(f)[name]
    return token


def custom_sleep(min=2, max=3):
    time.sleep(random.uniform(min, max))


def order_type_sellect(text):
    order_dict = {
        "전체": 1,
        "항공권 주문": 2,
        "디지털 주문": 3,
        "제품저정관리명령": 4,
        "온라인 게임 주문": 5,
        "호텔 주문": 6,
        "보험 주문": 7,
        "기업 구매 주문": 8
    }
    return order_dict.get(text)


def trans_status_sellect(text):
    trans_dict = {
        "전체": 1,
        "내 평가가 필요해": 2,
        "나는 평가했다.": 3,
        "상대방이 댓글을 달았내요": 4,
        "양측 모두 의견을 밝혔습니다.": 5
    }
    return trans_dict.get(text)


def review_status_sellect(text):
    review_dict = {
        "전체": 1,
        "구매자의 결제를 기다리는 중": 2,
        "결제 확인 중": 3,
        "구매자가 지불했습니다.": 4,
        "판매자가 배송함": 5,
        "거래성공": 6,
        "거래종료": 7,
        "환불 중인 주문": 8
    }
    return review_dict.get(text)


def after_sale_service_sellect(text):
    service_dict = {
        "전체": 1,
        "불평": 2,
        "환불": 3
    }
    return service_dict.get(text)
    

# 드라이버 초기화 (드라이버가 안켜지거나, 이미 켜져있거나, user.json이 잘못되어있거나)
def driver_init():
    try:
        user_data = get_secrets('Chrome')
        options = webdriver.ChromeOptions()
        options.add_argument("disable-gpu")
        options.add_argument(f"--user-data-dir={user_data}")
        options.add_experimental_option('excludeSwitches', ['enable-automation'])
        options.add_experimental_option("detach", True)

        driver = webdriver.Chrome(options=options)
        driver.maximize_window()
   
        driver.implicitly_wait(10)
        driver.get("https://buyertrade.taobao.com/trade/itemlist/list_bought_items.htm")
    except SessionNotCreatedException:
        raise SessionNotCreatedException
    except KeyError:
        raise KeyError
    except InvalidArgumentException:
        raise InvalidArgumentException
    return driver


def driver_login(driver, log):
    for i in range(15):
        log(f"{i*4}/{60}초 이후에 자동로그인 시작됩니다. QR인증으로 로그인해 주세요.", "green")
        try :
            driver.find_element(By.CLASS_NAME, 'search-mod__more-button___nbIba')
            log("로그인 성공이 확인되었습니다. 잠시만 기다려 주세요.", "blue")
            return driver, False
        except NoSuchElementException:
            pass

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
    
    #시작날짜//*[@id="list-bought-items"]/div[5]/div/div/div/div[1]/input
    driver.find_element(By.XPATH, '//*[@id="tp-bought-root"]/form/div[2]/div[1]/div[2]/input[1]').click()
    custom_sleep()
    try:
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
    except NoSuchElementException:
        print("킹부분 버그입니다.")
        driver.find_element(By.XPATH, '//*[@id="list-bought-items"]/div[5]/div/div/div/div[1]/input').send_keys(start_date)
        custom_sleep()
        
        #주문종류 선택
        driver.find_element(By.XPATH, '//*[@id="tp-bought-root"]/form/div[2]/div[1]/div[1]/label/span[2]/span/span[1]').click()
        custom_sleep()
        driver.find_element(By.XPATH, f'//*[@id="list-bought-items"]/div[6]/div/div/div/ul/li[{order_type}]').click()
        custom_sleep()

        #거래상태 선택
        driver.find_element(By.XPATH, '//*[@id="tp-bought-root"]/form/div[2]/div[2]/div[1]/label/span[2]/span/span[1]').click()
        custom_sleep()
        driver.find_element(By.XPATH, f'//*[@id="list-bought-items"]/div[7]/div/div/div/ul/li[{trans_status}]').click()
        custom_sleep()

        #평가상태 선택
        driver.find_element(By.XPATH, '//*[@id="tp-bought-root"]/form/div[2]/div[2]/div[2]/label/span[2]').click()
        custom_sleep()
        driver.find_element(By.XPATH, f'//*[@id="list-bought-items"]/div[8]/div/div/div/ul/li[{review_status}]').click()
        custom_sleep()


        #후속서비스 선택
        driver.find_element(By.XPATH, '//*[@id="tp-bought-root"]/form/div[2]/div[2]/div[3]/label/span[2]/span/span[1]').click()
        custom_sleep()
        driver.find_element(By.XPATH, f'//*[@id="list-bought-items"]/div[9]/div/div/div/ul/li[{after_sale_service}]').click()
        custom_sleep()

        #끝날짜
        driver.find_element(By.XPATH, '//*[@id="tp-bought-root"]/form/div[2]/div[1]/div[2]/input[2]').click()
        custom_sleep()
        driver.find_element(By.CLASS_NAME, 'rc-calendar-input').send_keys(end_date)

        #검색버튼 클릭
        driver.find_element(By.XPATH, '//*[@id="tp-bought-root"]/form/div[2]/div[3]/button').click()
        custom_sleep()


    return driver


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
        if not img_link.startswith('https:'):
            img_link = 'https:' + img_link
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


def process_element(html_content, invoice_driver, driver):
    soup = BeautifulSoup(html_content, 'html.parser')
    result = []
    # 주문 번호 추출
    order_number = soup.select_one('tbody:nth-of-type(1) > tr > td:nth-of-type(1) > span > span:nth-of-type(3)').text

    # TODO : 다른방법으로 request없이 진행하자
    # 1. 번호순으로 정렬하기
    # 2. 만약에 송장번호가 없는행에는 0 이렇게하기
    # 3. 리스트를 돌면서 송장번호에 마우스 올리기
    # 4. 근데 그러면 다음으로 가는 로직이 막힘.
    # 5. 솔직히 1000번정도 한거여서 막힌듯 5시에 다시시도 해보자 22~29까지

    # 아래부분에서 
    try :
        invoice_href = invoice_driver.find_element(By.ID, 'viewLogistic').get_attribute('href')
        driver.execute_script(f"window.open('{invoice_href}');")
        custom_sleep(2,3)
        driver.switch_to.window(driver.window_handles[1])
        
        custom_sleep(2,5)
        wait = WebDriverWait(driver, 10)
        invoice_number = wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="root"]/div[2]/div/div[3]/div[1]/div[1]/span[2]'))).text
        driver.close()
        driver.switch_to.window(driver.window_handles[0])
    except NoSuchElementException:
        invoice_number = "운송장번호 없음"

    buy_items = soup.select('tbody:nth-of-type(2) > tr')
    for item in buy_items:
        # 제목 추출
        title = item.select_one('td:nth-of-type(1) > div > div:nth-of-type(2) > p:nth-of-type(1) > a:nth-of-type(1) > span:nth-of-type(2)').text
        sub_title_tag = item.select_one('td:nth-of-type(1) > div > div:nth-of-type(2) > p:nth-of-type(2)')
        if sub_title_tag:
            title += "\n" + sub_title_tag.text

        # 항목 링크 추출
        item_link = item.select_one('td:nth-of-type(1) > div > div:nth-of-type(2) > p:nth-of-type(1) > a:nth-of-type(1)').get('href')

        # 비용 추출
        cost_tag = item.select_one('td:nth-of-type(2) > div > p:nth-of-type(2) > span:nth-of-type(2)')
        if not cost_tag:
            cost_tag = item.select_one('td:nth-of-type(2) > div > p > span:nth-of-type(2)')
        cost = cost_tag.text if cost_tag else "비용 정보 없음"

        # 이미지 링크 추출
        img_tag = item.select_one('td:nth-of-type(1) > div > div:nth-of-type(1) > a > img')
        img_link = img_tag.get('src') if img_tag else "이미지 없음"

        result.append([order_number, title, cost, item_link, img_link, invoice_number])
    print(result)
    return result


#get_산거리스
def get_buylist(driver, log, base_count):
    invoice_driver = driver.find_elements(By.CLASS_NAME, 'bought-table-mod__table___AnaXt.bought-wrapper-mod__table___3xFFM')
    
    # 각 element에 대해 process_element 함수를 순차적으로 실행합니다.
    all_results = []
    for i, invoice_element in enumerate(reversed(invoice_driver)):
        log.clear()
        log.setText(f"현재까지 {base_count + i} 데이터 완료")

        # WebElement의 HTML 콘텐츠를 문자열로 추출
        element_html = invoice_element.get_attribute('outerHTML')

        # 추출된 HTML을 process_element 함수에 전달
        result = process_element(element_html, invoice_element, driver)
        all_results.extend(result)

    # 중간 저장 하려면 여기서 해야 함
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
