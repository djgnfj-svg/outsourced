#셀레니움  기본시작
'''
새폴더 만들기
cd 새폴더
python -m venv venv
venv\Scripts\activate
pip install selenium, pyinstaller, pyside6, requests, beautifulsoup4
'''

# 셀레니움 기본 시작

# 셀레니움 기본 드리이버 초기화
from selenium import webdriver

def _driver_init():
    options = webdriver.ChromeOptions()
    options.add_experimental_option("excludeSwitches", ["enable-logging"])
    # options.add_argument("headless")

    driver = webdriver.Chrome(options=options)
    driver.implicitly_wait(5)
    driver.maximize_window()
    return driver

# 커스텀 함수
import time
import random
def _custom_sleep(min=2, max=4):
    time.sleep(random.uniform(min, max))

import json
def _get_secrets(name):
    with open('user.json', 'r', encoding='utf-8') as f:
        token = json.load(f)[name]
    return token

# 엑셀저장
import openpyxl
def _save_excel(result):
    wb = openpyxl.Workbook()
    sheet = wb.active
    sheet.append(['브랜드', '상품명', '빠른배송', '관심상품', '상품URL'])
    for r in result:
        sheet.append(r)
    wb.save('result.xlsx')

# 실행파일 만들기
# pyinstaller --onefile --noconsole selenium_base.py
## 드라이버 포함일떄
# pyinstaller --onefile --noconsole --add-binary "chromedriver.exe;." selenium_base.py

# 실행파일 테스트
# pyinstaller --onefile --noconsole --debug=all selenium_base.py