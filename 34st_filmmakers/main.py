#셀레니움  기본시작
'''
새폴더 만들기
cd 새폴더
python -m venv venv
venv\Scripts\activate
pip install openpyxl selenium requests beautifulsoup4 pyinstaller
'''

# 셀레니움 기본 시작
from datetime import datetime
import os
import time
import random
import json
import openpyxl

from bs4 import BeautifulSoup

from selenium import webdriver
from selenium.webdriver.common.by import By

def _driver_init():
    options = webdriver.ChromeOptions()
    options.add_experimental_option("excludeSwitches", ["enable-logging"])
    options.add_argument("disable-gpu")
    options.add_experimental_option('useAutomationExtension', False)

    driver = webdriver.Chrome(options=options)

    driver.implicitly_wait(8)
    driver.maximize_window()
    return driver

# 커스텀 함수
def _custom_sleep(min=1, max=2.5):
    time.sleep(random.uniform(min, max))

def _get_secrets(name):
    with open('user.json', 'r', encoding='utf-8') as f:
        token = json.load(f)[name]
    return token

# 엑셀스타일
def _style_excel(ws):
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
    ws.append(['이메일'])
    for r in result:
        ws.append(r)

    _style_excel(ws)
    wb.save(f'result_{time.strftime("%Y%m%d_%H%M%S")}.xlsx')

def login(driver):
    driver.get('https://www.filmmakers.co.kr')
    user_id = _get_secrets('ID')
    user_pw = _get_secrets('PW')
    driver.find_element(By.ID, 'user_id').send_keys(user_id)
    _custom_sleep(1, 2)
    driver.find_element(By.ID, 'user_pw').send_keys(user_pw)
    _custom_sleep(1, 2)
    driver.find_element(By.CLASS_NAME, 'ui.blue.fluid.submit.button').click()
    _custom_sleep(5, 7)

def check_date(start_date_input, end_date_input):
    try:
        start_date = datetime.strptime(start_date_input, '%Y-%m-%d')
        end_date = datetime.strptime(end_date_input, '%Y-%m-%d')
    except ValueError:
        return False
    
    if start_date > end_date:
        return False
    return True
    
    


def main():
    kind = input("1 :  배우 모집[전체], 2 : 모델/출연자 모집[전체], 3 : 스텝모집[전체] \n 원하는 종류를 선택해주세요 : ")
    if kind == '1':
        url = 'https://www.filmmakers.co.kr/actorsAudition'
    elif kind == '2':
        url = 'https://www.filmmakers.co.kr/performerWanted'
    elif kind == '3':
        url = 'https://www.filmmakers.co.kr/filmmakersWanted'
    else:
        os.system('msg * "잘못된 입력입니다. 프로그램을 다시 시작해 주세요."')
        driver.quit()
        return
    
    start_date_input = input("시작 날짜를 입력해주세요. (예: 2021-01-01)")
    end_date_input = input("종료 날짜를 입력해주세요. (예: 2021-01-31)")
    
    if not check_date(start_date_input, end_date_input):
        os.system('msg * "잘못된 입력입니다. 프로그램을 다시 시작해 주세요."')
        driver.quit()
        return

    start_date = datetime.strptime(start_date_input, '%Y-%m-%d')
    end_date = datetime.strptime(end_date_input, '%Y-%m-%d')
    driver = _driver_init()
    login(driver)
    # url = 'https://www.filmmakers.co.kr/actorsAudition/20048238?member_srl=20043975'
    driver.get(url)
    _custom_sleep(2,4)

    now_page = 1
    rtn = []
    while True:
        board_list = driver.find_elements(By.ID, 'board-list')
        for board in board_list:
            board_date = datetime.strptime(board.find_element(By.CLASS_NAME, 'content.date').text.split(' ')[0], '%Y-%m-%d')
            if start_date <= board_date <= end_date:
                link = board.find_element(By.CLASS_NAME, 'block').get_attribute('href')
                driver.execute_script(f"window.open('{link}')")
                # 새탭으로 열기
                driver.switch_to.window(driver.window_handles[-1])
                _custom_sleep(2,4)
                temp = BeautifulSoup(driver.page_source, 'html.parser')
                lock = temp.find('i', class_='lock icon')
                if lock:
                    driver.close()
                    driver.switch_to.window(driver.window_handles[0])
                    _custom_sleep(2,4)
                    continue
                # TODO : 이메일 가져오기
                table = driver.find_element(By.CLASS_NAME, 'ui.unstackable.striped.celled.table').find_elements(By.TAG_NAME, 'tr')
                for tr in table:
                    if '이메일' in tr.text:
                        email = tr.find_elements(By.TAG_NAME, 'td')[-1].text
                        rtn.append([email])
                        break
                # 새탭 닫기
                driver.close()
                driver.switch_to.window(driver.window_handles[0])
                _custom_sleep(2,4)
            else:
                continue
        if board_date < start_date:
            break
        now_page += 1
        driver.get(f'{url}/page/{now_page}')
        _custom_sleep(2,4)
    _save_excel(rtn)
    driver.quit()
if __name__ == "__main__":
    main()


# 실행파일 만들기
# pyinstaller --onefile  main.py
