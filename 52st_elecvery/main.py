'''
python -m venv venv
venv\Scripts\activate
pip install selenium requests beautifulsoup4 openpyxl
'''

import re
import time
import random
import openpyxl
import requests

from datetime import datetime
from selenium import webdriver
from bs4 import BeautifulSoup


def _custom_sleep(min=1, max=2.5):
    time.sleep(random.uniform(min, max))


def clean_text(text):
    return re.sub(r'[\\\/\?\*\[\]]+', '', text)


def _driver_init():
    options = webdriver.ChromeOptions()
    # 기타 옵션
    options.add_argument("disable-gpu")
    options.add_experimental_option('useAutomationExtension', False)
    options.add_experimental_option("excludeSwitches", ["enable-logging"])

    driver = webdriver.Chrome(options=options)
    driver.implicitly_wait(8)
    driver.maximize_window()
    _custom_sleep()
    return driver


def get_urls():
    wb = openpyxl.load_workbook('input.xlsx')
    ws = wb.active
    urls = []

    for row in ws.iter_rows(min_row=2, max_row=ws.max_row, min_col=1, max_col=1, values_only=True):
        if row[0] is not None:
            urls.append(row[0])
    wb.close()
    return urls


def main():
    # 워크북 및 시트 생성
    wb = openpyxl.Workbook()
    ws = wb.active

    # 엑셀 헤더 설정
    ws.append(['이름', '시작 시간', '종료 시간', '차이'])

    # 웹 드라이버 초기화
    # driver = _driver_init()
    now_time = datetime.now().strftime('%Y%m%d_%H:%M')

    # 추적 중인 주차장 정보 (딕셔너리 형식: 주차장 번호: 시작 시간)
    tracking_info = {}
    save_info = {}
    urls = get_urls()
    counts = 1
    import urllib3

    # InsecureRequestWarning 경고만 비활성화
    urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)
    host = 'brd.superproxy.io:22225'
    user_name = 'brd-customer-hl_a5b4c284-zone-web_unlocker1'
    password = 'j75b7xod8y3s'
    proxy_url = f'http://{user_name}:{password}@{host}'

    proxies = {"http" : proxy_url, "https": proxy_url}
    while True:
        for url in urls:
            # 웹 페이지 방문
            print(f"{counts}번째 조회중...")
            response = requests.get(url, proxies=proxies, verify=False)
            _custom_sleep(120, 180)
            if response.status_code != 200:
                print(f"Error: {response.status_code}")
                return
            counts += 1
            soup = BeautifulSoup(response.text, 'html.parser')
            card_list = soup.find('div', {'class': 'grid grid-cols-2 gap-2 place-items-stretch'})
            if card_list:
                print("현재 추적중인 주차장 수:", len(tracking_info))
                for card in card_list.find_all('div', recursive=False):  # div를 직접 찾도록 수정
                    title = card.find_all('div')[0].text
                    number = 'charge_' + card.find_all('div')[2].text.strip()
                    unique = soup.find('h1', class_='headline3-emphasized text-semantic/text/neutral/default dark:text-dark/semantic/text/neutral/default').text
                    unique_number = f"{unique}_{number}"

                    # 충전 가능한 주차장인 경우
                    if title == '충전가능':
                        # 이미 추적 중인 주차장인 경우
                        if unique_number in tracking_info:
                            now = datetime.now()
                            start_time = tracking_info[unique_number]
                            duration = now - start_time
                            ws.append([url, title, start_time, now, duration])
                            print(url, title, start_time, now, duration)
                            wb.save(f'{now_time}_output.xlsx')
                            # 추적 목록에서 제거
                            del tracking_info[unique_number]
                        else:
                            save_info[unique_number] = True
                    else:
                        if unique_number in save_info:
                            tracking_info[unique_number] = datetime.now()
                            del save_info[unique_number]

if __name__ == "__main__":
    main()

# 실행파일 만들기
# pyinstaller --onefile main.py