'''
python -m venv venv
venv\Scripts\activate
pip install selenium requests beautifulsoup4


ui가 있을때
pip install openpyxl selenium requests beautifulsoup4 pyinstaller pyside6 debugpy
pyside6-uic ui.ui -o ui.py
'''
import re
import os
import json
import time
import random
import openpyxl

from selenium import webdriver
from selenium.webdriver.common.by import By
from bs4 import BeautifulSoup

from PySide6.QtWidgets import QApplication, QMainWindow


def _style_excel(ws):
    for row in ws.iter_rows(min_row=2, max_row=ws.max_row, min_col=2, max_col=3):
        for cell in row:
            cell.hyperlink = cell.value
            cell.style = "Hyperlink"
    for row in ws.iter_rows(min_row=1, max_row=ws.max_row):
        for cell in row:
            cell.border = openpyxl.styles.Border(left=openpyxl.styles.Side(style='thin'), right=openpyxl.styles.Side(style='thin'), top=openpyxl.styles.Side(style='thin'), bottom=openpyxl.styles.Side(style='thin'))
    ws.auto_filter.ref = ws.dimensions
    ws.auto_filter.add_filter_column(0, ["1", "2", "3", "4", "5", "6", "7", "8", "9", "10"])
    ws.auto_filter.add_sort_condition("A2:A1000")

def _save_excel(result, file_root='./',file_name='result', tap_name='결과', date=True):
    if date:
        file_name = time.strftime("%Y%m%d") + "_" + file_name
    if ".xlsx" not in file_name:
        file_name += '.xlsx'

    try:
        wb = openpyxl.load_workbook(file_root + file_name)
    except FileNotFoundError:
        wb = openpyxl.Workbook()

    if tap_name not in wb.sheetnames:
        ws = wb.create_sheet(tap_name)
        if 'Sheet' in wb.sheetnames:
            wb.remove(wb['Sheet'])
    else:
        ws = wb[tap_name]

    ws.append(['썸네일', '상품명', '등록일', '리뷰갯수', '베스트 + 신상'])
    for r in result:
        ws.append(r)
    
    # _style_excel(ws)
    wb.save(f'{file_root + file_name}')
    wb.close()

    message_box("알림", "엑셀 저장이 완료 되었습니다.")

def _custom_sleep(min=1, max=2.5):
    time.sleep(random.uniform(min, max))

def _get_secrets(name, file_name='user.json'):
    with open(file_name, 'r', encoding='utf-8') as f:
        token = json.load(f)[name]
    return token

def message_box(title, text):
    os.system(f'msg * "{title}" "{text}"')

def clean_text(text):
    return re.sub(r'[\\\/\?\*\[\]]+', '', text)

def get_text(soup, class_name):
    element = soup.find('span', {'class': class_name})
    return element.text if element is not None else ""

def _driver_init():
    options = webdriver.ChromeOptions()
    # 자기 크롬으로
    # user_data = _get_secrets('Chrome')
    # options.add_argument(f"user-data-dir={user_data}")
    
    # 브라우저 숨기기
    # options.add_argument("headless")

    # 기타 옵션
    options.add_argument("disable-gpu")
    options.add_experimental_option('useAutomationExtension', False)
    options.add_experimental_option("excludeSwitches", ["enable-logging"])

    driver = webdriver.Chrome(options=options)
    driver.implicitly_wait(8)
    driver.maximize_window()
    _custom_sleep()
    return driver

def main():
    driver = _driver_init()
    driver.quit()

# def product_main():
#     app = QApplication()
#     window = MainWindow()
#     window.show()
#     app.exec()

if __name__ == "__main__":
    # UI가 있을때
    # product_main()
    
    # UI가 없을때
    main()

# 실행파일 만들기
# pyinstaller --onefile --noconsole main.py