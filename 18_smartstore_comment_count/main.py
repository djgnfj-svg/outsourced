import time
import random
import openpyxl

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.common.exceptions import NoSuchElementException

from collections import defaultdict
from bs4 import BeautifulSoup

def _driver_init():
    options = webdriver.ChromeOptions()
    options.add_experimental_option("excludeSwitches", ["enable-logging"])
    options.add_argument("disable-gpu")
    # options.add_argument("headless")

    driver = webdriver.Chrome(options=options)
    driver.implicitly_wait(8)
    driver.maximize_window()
    return driver

# 커스텀 함수
def _custom_sleep(min=1, max=2):
    time.sleep(random.uniform(min, max))

import json
def _get_secrets(name):
    with open('user.json', 'r', encoding='utf-8') as f:
        token = json.load(f)[name]
    return token

# 엑셀스타일
def _style_excel(ws):
    # for row in ws.iter_rows(min_row=2, max_row=ws.max_row, min_col=2, max_col=3):
    #     for cell in row:
    #         cell.hyperlink = cell.value
    #         cell.style = "Hyperlink"
    for row in ws.iter_rows(min_row=1, max_row=ws.max_row):
        for cell in row:
            cell.border = openpyxl.styles.Border(left=openpyxl.styles.Side(style='thin'), right=openpyxl.styles.Side(style='thin'), top=openpyxl.styles.Side(style='thin'), bottom=openpyxl.styles.Side(style='thin'))
    ws.auto_filter.ref = ws.dimensions
    ws.auto_filter.add_filter_column(0, ["1", "2", "3", "4", "5", "6", "7", "8", "9", "10"])
    ws.auto_filter.add_sort_condition("A2:A1000")

# 엑셀저장
def _save_excel(result):
    wb = openpyxl.Workbook()
    ws = wb.active
    ws.append(['이름', '리뷰갯수'])
    for r in result:
        ws.append(r)

    # _style_excel(ws) # 스타일을 적용하는 함수가 필요하다면 이 부분을 주석 해제하세요.

    # 오늘날짜 파일명으로 저장
    wb.save(f'./{time.strftime("%Y%m%d")}_result.xlsx')

def main():
    counter = defaultdict(int)
    # url = input('URL을 입력하세요: ')
    driver = _driver_init()
    driver.get('https://smartstore.naver.com/thedreamhouse/products/4705743207?NaPm=ct%3Dlt53jhs8%7Cci%3Da90cb29f42c874aece8c0c580eb5a6120d79e395%7Ctr%3Dslsl%7Csn%3D746957%7Chk%3Db88ea4b32adb66b8ff993c55f51a14ad5cd1200a')
    rtn = []

    _custom_sleep()
    driver.find_element(By.CSS_SELECTOR, '._11xjFby3Le.N\\=a\\:tab\\.review').click()
    _custom_sleep()
    driver.find_element(By.CSS_SELECTOR, '._10_10Mjj1x.N\\=a\\:rvs\\.srecent').click()
    _custom_sleep()

    main_count = 0
    new_page = 1
    while True:
        reviews = driver.find_elements(By.CLASS_NAME, 'BnwL_cs1av')
        for review in reviews:
            outer_html = review.find_element(By.CLASS_NAME, '_2FXNMst_ak').get_attribute('innerHTML')
            # BeautifulSoup 객체를 생성합니다.
            soup = BeautifulSoup(outer_html, 'html.parser')

            # 모든 자손 요소들의 텍스트를 제거합니다.
            for child in soup.descendants:
                if child.string:
                    first_child_text = child.string
                    break
            if first_child_text is not None:
                counter[first_child_text] += 1
                main_count += 1
                if main_count == 1000:
                    break
        if main_count == 1000:
            break
        try :
            pages = driver.find_elements(By.CSS_SELECTOR, '.UWN4IvaQza.N\\=a\\:rvs\\.page')
        except NoSuchElementException as e:
            break
        for page in pages:
            if page.text == str(new_page + 1):
                page.click()
                new_page += 1
                _custom_sleep()
                break
        

    # counter를 출력합니다.
    for first_child_text, count in counter.items():
        print(f'{first_child_text}: {count}')
    result = [[first_child_text, count] for first_child_text, count in counter.items()]
    _save_excel(result)
    driver.quit()

if __name__ == "__main__":
    main()


# 실행파일 만들기
# pyinstaller --onefile --noconsole main.py
# 실행파일 테스트
# pyinstaller --onefile --noconsole --debug=all main.py