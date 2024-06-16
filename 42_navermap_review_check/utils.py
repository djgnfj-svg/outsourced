import os
import re
import time
import random
import openpyxl

from selenium import webdriver

def clean_text(text):
    return re.sub(r'[\\\/\?\*\[\]]+', '', text)


def get_text(soup, class_name):
    element = soup.find('span', {'class': class_name})
    return element.text if element is not None else ""
def _driver_init():
    options = webdriver.ChromeOptions()
    options.add_argument("--disable-blink-features=AutomationControlled")  # 로봇이 아니라는 옵션 설정
    options.add_argument("disable-gpu")
    
    options.add_experimental_option("excludeSwitches", ["enable-logging"])
    options.add_experimental_option("excludeSwitches", ["enable-automation"])
    options.add_experimental_option('useAutomationExtension', False)

    driver = webdriver.Chrome(options=options)

    driver.implicitly_wait(8)
    driver.maximize_window()
    return driver

def message_box(title, text):
    os.system(f'msg * "{title}" "{text}"')
    
def _custom_sleep(min=1.3, max=2.5):
    time.sleep(random.uniform(min, max))


# 엑셀스타일
def _style_excel(ws):
    for row in ws.iter_rows(min_row=1, max_row=ws.max_row):
        for cell in row:
            cell.border = openpyxl.styles.Border(left=openpyxl.styles.Side(style='thin'), right=openpyxl.styles.Side(style='thin'), top=openpyxl.styles.Side(style='thin'), bottom=openpyxl.styles.Side(style='thin'))
    ws.auto_filter.ref = ws.dimensions
    ws.auto_filter.add_filter_column(0, ["1", "2", "3", "4", "5", "6", "7", "8", "9", "10"])
    ws.auto_filter.add_sort_condition("A2:A1000")
    

# 엑셀저장
def _save_excel(result, file_root='./',file_name='result', tap_name=None, date=True):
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