import time
import random
import openpyxl

from selenium import webdriver
from selenium.webdriver.common.by import By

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

    _style_excel(ws)
    #오늘날짜 파일명으로 저장
    wb.save(f'./{time.strftime("%Y%m%d")}_result.xlsx')

def main():
    # url = input('URL을 입력하세요: ')
    driver = _driver_init()
    driver.get('https://smartstore.naver.com/thedreamhouse/products/4705743207?NaPm=ct%3Dlt53jhs8%7Cci%3Da90cb29f42c874aece8c0c580eb5a6120d79e395%7Ctr%3Dslsl%7Csn%3D746957%7Chk%3Db88ea4b32adb66b8ff993c55f51a14ad5cd1200a')
    _custom_sleep()
    driver.find_element(By.CSS_SELECTOR, '._11xjFby3Le.N\\=a\\:tab\\.review').click()
    _custom_sleep()

    driver.find_element(By.CLASS_NAME, '_208K7y1zIB').click()
    focus = driver.find_element(By.CLASS_NAME, '_2uUGgZJ4lL')
    menus = focus.find_elements(By.CLASS_NAME, '_Fnb_9isiB.eg-flick-panel')

    rtn = []
    menus[0].click()
    main_count = 0
    while True:
        main_menus = focus.find_elements(By.XPATH, './ul/li')
        try:
            main_menu = main_menus[main_count]
        except IndexError:
            break
        if main_count > 0:
            main_menus[main_count-1].click()
        main_text = main_menu.text
        main_menu.click()
        _custom_sleep()
        menus[1].click()
        _custom_sleep()
        sub_count = 0
        while True:
            sub_menus = focus.find_elements(By.XPATH, './ul/li')
            try:
                sub_menu = sub_menus[sub_count]
            except IndexError:
                sub_menus[sub_count-1].click()
                break
            if sub_count > 0:
                sub_menus[sub_count-1].click()
            sub_text = sub_menu.text
            sub_menu.click()
            _custom_sleep()
            menus[2].click()
            _custom_sleep()
            for option_menu in focus.find_elements(By.XPATH, './ul/li'):
                option_text = option_menu.text
                option_menu.click()
                _custom_sleep()
                #TODO : 리뷰갯수 가져오기
                reviews = driver.find_element(By.CSS_SELECTOR, '.bqfP7vNY6H._22rZEz1TiA.N\\=a\\:rvs\\.optsearch').text.split('\n')[0]
                print(f'{main_text}_{sub_text}_{option_text}', reviews.split('개')[0])
                rtn.append([f'{main_text}_{sub_text}_{option_text}', reviews.split('개')[0]])
                option_menu.click()
            menus[1].click()
            _custom_sleep()
            sub_count += 1
        menus[0].click()
        _custom_sleep()
        main_count += 1

    _save_excel(rtn)
    driver.quit()

if __name__ == "__main__":
    main()


# 실행파일 만들기
# pyinstaller --onefile --noconsole main.py
# 실행파일 테스트
# pyinstaller --onefile --noconsole --debug=all main.py