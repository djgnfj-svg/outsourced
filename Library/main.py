#셀레니움  기본시작
'''
python -m venv venv
venv\Scripts\activate
pip install openpyxl selenium requests beautifulsoup4 pyinstaller
'''
# 셀레니움 기본 드리이버 초기화
import time
import json
import random
import openpyxl

from selenium import webdriver
from selenium.webdriver.common.by import By

from bs4 import BeautifulSoup

def _driver_init(url):
    options = webdriver.ChromeOptions()
    # 자기 크롬으로
    # user_data = _get_secrets('Chrome')
    # options.add_argument(f"user-data-dir={user_data}")
    
    # options.add_argument("headless")
    options.add_experimental_option("excludeSwitches", ["enable-logging"])
    options.add_argument("disable-gpu")
    options.add_experimental_option('useAutomationExtension', False)

    driver = webdriver.Chrome(options=options)

    driver.implicitly_wait(8)
    driver.maximize_window()
    driver.get(url)
    _custom_sleep()
    return driver

# 커스텀 함수
def _custom_sleep(min=1, max=2.5):
    time.sleep(random.uniform(min, max))

def _get_secrets(name, file_name='user.json'):
    with open(file_name, 'r', encoding='utf-8') as f:
        token = json.load(f)[name]
    return token

# 엑셀저장
def _save_excel(result, file_name='result.xlsx', tap_name=None):
    file_root = './'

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
    wb.save(f'{file_root +{time.strftime("%Y%m%d_%H%M")} + "_" + file_name}')
def _main_logic(driver):
    rtn = []
    # 메인 로직
    return rtn

def main():
    driver = _driver_init(url = 'https://www.naver.com')
    _custom_sleep()
    rtn = _main_logic(driver)    
    _save_excel(rtn)
    driver.quit()
if __name__ == "__main__":
    main()


# 실행파일 만들기
# pyinstaller --onefile --noconsole main.py