import time
import random
import json
import openpyxl
import os
import re

from datetime import datetime, timedelta
from bs4 import BeautifulSoup

from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.common.exceptions import NoSuchElementException, ElementNotInteractableException

from selenium.webdriver.chrome.options import Options
from ui import filter_setting

def _driver_init():
    options = Options()
    options.add_experimental_option("excludeSwitches", ["enable-logging"])
    # options.add_argument("headless")
    # current_directory = os.path.dirname(os.path.abspath(__file__))
    # chrome_driver_path = os.path.join(current_directory, 'chromedriver.exe')
    # service = Service(executable_path=chrome_driver_path)
    # 꺼지는거 방지
    options.add_experimental_option("detach", True)
    options.add_argument("disable-gpu")

    driver = webdriver.Chrome(options=options)
    driver.implicitly_wait(10)
    driver.maximize_window()
    return driver

# 커스텀 함수
def _custom_sleep(min=2, max=4):
    time.sleep(random.uniform(min, max))


def _driver_login(driver: webdriver.Chrome):
    driver.get('https://kream.co.kr/login')
    driver.find_element(By.XPATH, '//*[@id="wrap"]/div[4]/div/div/div[1]/div/input').send_keys(_get_secrets('ID'))
    _custom_sleep()
    driver.find_element(By.XPATH, '//*[@id="wrap"]/div[4]/div/div/div[2]/div/input').send_keys(_get_secrets('PW'))
    _custom_sleep()
    driver.find_element(By.CLASS_NAME, 'btn.full.solid').click()
    _custom_sleep()
    return driver


def _get_secrets(name):
    with open('user.json', 'r', encoding='utf-8') as f:
        token = json.load(f)[name]
    return token


def main(driver: webdriver.Chrome, count: int):
    result = []
    seven_days_ago = datetime.now() - timedelta(days=7)
    i = 0
    if count == 0:
        count = 10000
    for _ in range(int(count)):
        number = i + 1
        # 나가기
        try:
            temp = driver.find_element(By.XPATH, f'//*[@id="__layout"]/div/div[3]/div[3]/div/div[3]/div/div[1]/div[{number}]')
        except NoSuchElementException:
            print('더이상 상품이 없습니다.')
            break
        # 빠른배송
        # 만약 temp의 class가 search_result_item search-keyword-collection 이면 continue
        if temp.get_attribute('class') == 'search_result_item search-keyword-collection':
            i += 1
            continue
        try :
            quick_delivery = temp.find_element(By.XPATH, './div/a/div[2]/div[2]/div/span').text
        except:
            quick_delivery = '빠른배송 미지원'
        # 브랜드
        brand = temp.find_element(By.CLASS_NAME, 'product_info_brand.brand').text
        # 상품URL
        product_url = temp.find_element(By.CLASS_NAME, 'item_inner').get_attribute('href')
        # 상품명
        title = temp.find_element(By.CLASS_NAME, 'name').text
        # 관심상품
        wish = temp.find_element(By.CLASS_NAME, "wish_figure").text.replace(',', '').replace('만', '0000').replace(".", "")
        wish = int(wish) if wish != '' else 0
        # 스타일
        style = temp.find_element(By.CLASS_NAME, "review_figure").text.replace(',', '')
        style = int(style) if style != '' else 0
        # 포커스 이동
        driver.execute_script(f"window.open('{product_url}');")
        _custom_sleep()
        driver.switch_to.window(driver.window_handles[1])


        # 모델번호(in)
        try:
            driver.find_element(By.CLASS_NAME, 'product_figure_wrap.lg')
            count = 4
        except:
            count = 3
        
        soup = BeautifulSoup(driver.page_source, 'html.parser')
        button = soup.find('button', class_='display_button xlarge gray_filled disabled block')
        if button is not None and "일시" in button.text:
            i += 1
            driver.close()
            driver.switch_to.window(driver.window_handles[0])
            continue
        option = soup.find('div', class_='detail-size')
        if option is not None and "옵션 선택" in option.text:
            i += 1
            driver.close()
            driver.switch_to.window(driver.window_handles[0])
            continue
                    
        model_number = driver.find_element(By.XPATH, f'//*[@id="wrap"]/div[4]/div[1]/div[1]/div[2]/div/div[1]/div[{count}]/div/dl/div[3]/div[2]').text
        
        # 보관가능여부
        is_storages = driver.find_elements(By.CLASS_NAME, 'way-status-thumbnail')
        for storage in is_storages:
            img = storage.find_element(By.TAG_NAME, 'img')
            src = img.get_attribute('src')
            if src == 'https://kream-phinf.pstatic.net/MjAyMTExMjFfMjE5/MDAxNjM3NDczODM5MTg0.K9c0FOdeJAbdW_bXJhclA3yN45iwcP4kpqkaspFLEJAg.TeEwjmB0EDj7ll3uQVR4GRw5IRVCpQ8-iiibQEMf-KYg.PNG/a_f82951f1984b404db30b9c4fca4bd695.png':
                is_storage = '보관가능'
                break
        else:
            is_storage = '보관불가능'

        # 최근거래가
        recent_deal_price = driver.find_element(By.XPATH, f'//*[@id="wrap"]/div[4]/div[1]/div[1]/div[2]/div/div[1]/div[{count}]/div/dl/div[1]/div[2]/div[1]/span[1]').text.replace(',', '')
        recent_deal_price = int(recent_deal_price) if recent_deal_price != '' and recent_deal_price != '-' else 0
        # 즉시구매가
        buy_now_price = driver.find_element(By.XPATH, f'//*[@id="wrap"]/div[4]/div[1]/div[1]/div[2]/div/div[1]/div[{count + 1}]/div/button[1]/div/span[1]/em').text.replace(',', '')
        buy_now_price = int(buy_now_price) if buy_now_price != '' and buy_now_price != '-' else 0
        # 즉시 판매가
        sell_now_price = driver.find_element(By.XPATH, f'//*[@id="wrap"]/div[4]/div[1]/div[1]/div[2]/div/div[1]/div[{count + 1}]/div/button[2]/div/span[1]/em').text.replace(',', '')
        sell_now_price = int(sell_now_price) if sell_now_price != '' and sell_now_price != '-' else 0
        # 발매가
        release_price = driver.find_element(By.XPATH, f'//*[@id="wrap"]/div[4]/div[1]/div[1]/div[2]/div/div[1]/div[{count}]/div/dl/div[2]/div[2]').text.replace(',', '')
        match = re.search(r'\((.*?)\)', release_price)
        if match:
            release_price = match.group(1).replace("약 ", "")
        release_price = re.sub(r'[^0-9]', '', release_price)
        release_price = int(release_price) if release_price != '' else 0


        # 클릭
        try:
            driver.find_element(By.CLASS_NAME, 'btn.outlinegrey.full.medium').click()
        except (NoSuchElementException, ElementNotInteractableException):
            sales_volume_7_days = 0
            transaction_volume_7_days = 0
            sales_volume_30_days = 0
            transaction_volume_30_days = 0
            driver.close()
            _custom_sleep()
            result.append([number,
                            quick_delivery,
                            is_storage,
                            brand,
                            product_url,
                            title,
                            model_number,
                            recent_deal_price,
                            buy_now_price,
                            sell_now_price,
                            release_price,
                            sales_volume_7_days,
                            transaction_volume_7_days,
                            sales_volume_30_days,
                            transaction_volume_30_days,
                            wish,
                            style
                            ])
            driver.switch_to.window(driver.window_handles[0])
            i += 1
            continue

        # 평균거래량 계산
        j = 1
        sales_volume_7_days = 0
        transaction_volume_7_days = 0
        sales_volume_30_days = 0
        transaction_volume_30_days = 0
        seven_days_ago = datetime.now() - timedelta(days=7)
        thirty_days_ago = datetime.now() - timedelta(days=30)

        body = driver.find_element(By.XPATH, '//*[@id="panel1"]/div/div/div[2]')
        while True:
            try :
                days = body.find_element(By.XPATH, f'./div[{j}]/div[3]/span').text
                sales = body.find_element(By.XPATH, f'./div[{j}]/div[2]/span').text
                sales = sales.replace('원','').replace(',', '')
                j += 1
            except NoSuchElementException:
                break
            date = datetime.strptime(days, "%y/%m/%d")
            if date < thirty_days_ago:
                break

            sales_int = int(sales)
            if date >= seven_days_ago:
                sales_volume_7_days += sales_int
                transaction_volume_7_days += 1
            sales_volume_30_days += sales_int
            transaction_volume_30_days += 1

            if j % 20 == 0:
                driver.execute_script('arguments[0].scrollTop = arguments[0].scrollHeight', body)
                time.sleep(1)

        if transaction_volume_7_days == 0:
            pass
        else:
            sales_volume_7_days = int(sales_volume_7_days / transaction_volume_7_days)
        if transaction_volume_30_days == 0:
            pass
        else:
            sales_volume_30_days = int(sales_volume_30_days / transaction_volume_30_days)
        # 포커스 이동
        _custom_sleep()
            
        driver.close()
        result.append([number, 
                       quick_delivery, 
                       is_storage,
                       brand, 
                       product_url,
                       title, 
                       model_number, 
                        recent_deal_price,
                        buy_now_price,
                        sell_now_price,
                        release_price,
                        sales_volume_7_days,
                        transaction_volume_7_days,
                        sales_volume_30_days,
                        transaction_volume_30_days,
                        wish,
                        style
                       ])
        _custom_sleep()
        driver.switch_to.window(driver.window_handles[0])
        i += 1
        if i % 16 == 0:
            driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
            _custom_sleep()
    return result


def _style_excel(ws):
    ws.column_dimensions['A'].width = 10
    ws.column_dimensions['B'].width = 20
    ws.column_dimensions['C'].width = 20
    ws.column_dimensions['D'].width = 20
    ws.column_dimensions['E'].width = 50
    ws.column_dimensions['F'].width = 50
    ws.column_dimensions['G'].width = 20
    ws.column_dimensions['H'].width = 20
    ws.column_dimensions['I'].width = 20
    ws.column_dimensions['J'].width = 20
    ws.column_dimensions['K'].width = 20
    ws.column_dimensions['L'].width = 20
    ws.column_dimensions['M'].width = 20
    ws.column_dimensions['N'].width = 20
    ws.column_dimensions['O'].width = 20

    #표만들기
    for row in ws.iter_rows(min_row=1, max_row=1):
        for cell in row:
            cell.font = openpyxl.styles.Font(bold=True)
            cell.fill = openpyxl.styles.PatternFill(start_color="00FF00", end_color="00FF00", fill_type="solid")
            cell.alignment = openpyxl.styles.Alignment(horizontal="center", vertical="center")
    for row in ws.iter_rows(min_row=2, max_row=ws.max_row):
        for cell in row:
            cell.alignment = openpyxl.styles.Alignment(horizontal="center", vertical="center")
            

    # E 열에 하이퍼링크 추가
    for row in ws.iter_rows(min_row=2, max_row=ws.max_row, min_col=5, max_col=5):
        for cell in row:
            cell.hyperlink = cell.value
            cell.style = "Hyperlink"

    # G부터 모두 숫자로 변경
    for row in ws.iter_rows(min_row=2, max_row=ws.max_row, min_col=7, max_col=15):
        for cell in row:
            cell.number_format = '#,##0'
    # 테두리 추가
    for row in ws.iter_rows(min_row=1, max_row=ws.max_row):
        for cell in row:
            cell.border = openpyxl.styles.Border(left=openpyxl.styles.Side(style='thin'), right=openpyxl.styles.Side(style='thin'), top=openpyxl.styles.Side(style='thin'), bottom=openpyxl.styles.Side(style='thin'))

    # 정렬가능한 표로 만들기
    ws.auto_filter.ref = ws.dimensions
    ws.auto_filter.add_filter_column(0, ["1", "2", "3", "4", "5", "6", "7", "8", "9", "10"])
    ws.auto_filter.add_sort_condition("A2:A1000")


def _save_excel(result):
    wb = openpyxl.Workbook()
    sheet = wb.active
    headers = ["순번", "빠른배송", "보관가능여부", "브랜드", "상품주소", "상품명", "모델번호", "최근거래가", "즉시구매가", "즉시판매가", "발매가", "7일 평균 판매가", "7일 거래량", "30일 평균 거래가  ", "30일 거래량", "관심", "스타일"]
    sheet.append(headers)

    for r in result:
        sheet.append(r)

    _style_excel(sheet)
    # 현재 날짜와 시간을 얻습니다.
    now = datetime.now()
    # 파일 이름을 생성합니다. 이는 'result_YYYYMMDD_HHMMSS.xlsx' 형식을 따릅니다.
    filename = 'result_{}_{}.xlsx'.format(now.strftime('%Y%m%d'), now.strftime('%H%M%S'))
    
    wb.save(filename)


def sort_filter_setting(num):
    category_map = {
        1: "popular",
        2: "male_popularity",
        3: "female_popularity",
        4: "pricepremium",
        5: "pricepremium%5Basc%5D",
        6: "lowest_ask",
        7: "highest_bid",
        8: "wish",
        9: "style_tags",
        10: "date_released"
    }
    return category_map.get(num, "해당하는 카테고리가 없습니다.")


def sort_filter():
    num = input('정렬을 선택해주세요. (1. 인기순 2. 남성인기순 3. 여성인기순 4. 프리미엄 높은순 5. 프리미엄 낮은순 6. 낮은 구매가순 7 높은 판매가순 8. 관심많은순 9. 스타일 많은순 10. 발매일순): ')
    return sort_filter_setting(int(num))


if __name__ == '__main__':
    os.system('cls')
    keyword = input('검색어를 입력하세요: ')
    count = int(input('몇개의 상품을 크롤링 하시겠습니까? (숫자만 입력, 0은 전부다): '))
    category_id = filter_setting()
    category_ids = ",".join(map(str, category_id))
    sort = sort_filter()
    try :
        driver = _driver_init()
        driver = _driver_login(driver)
        driver.get(f'https://kream.co.kr/search?keyword={keyword}&shop_category_id={category_ids}&sort={sort}')
        _custom_sleep(3,5)
        result = main(driver, count)
    except Exception as e:
        #log.txt 파일에 에러 로그 저장
        with open('log.txt', 'w') as f:
            f.write(str(e))
        driver.quit()
        raise e
    print("크롤링 완료, 엑셀파일로 저장합니다.")
    _save_excel(result)
    print("저장 완료")
    _custom_sleep()
    driver.quit()
    
# 실행파일 테스트
# pyinstaller --onefile main.py 