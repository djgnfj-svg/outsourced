'''
python -m venv venv
venv\Scripts\activate
pip install openpyxl selenium requests beautifulsoup4 pyinstaller
'''
import os

import openpyxl
import requests

from utils import _custom_sleep, get_text, clean_text, _save_excel, _driver_init

from bs4 import BeautifulSoup
from selenium.webdriver.common.by import By
from datetime import datetime, timedelta

def main():
    current_date = datetime.now()
    # 시작할때 naver_errorlog.txt, daum_errorlog.txt 파일이 있으면 삭제
    if os.path.exists('naver_errorlog.txt'):
        os.remove('naver_errorlog.txt')
    
    # 파일을 읽어와서 찾아야하는 주소 정리
    # 그 주소에서 찾아야하는 ID를 정리

    place_list = []
    user_list = []
    wb = openpyxl.load_workbook('temp.xlsx')
    ws = wb.active
    for row in ws.iter_rows(min_row=2, max_row=ws.max_row, min_col=1, max_col=1):
        for cell in row:
            place_list.append(cell.value)
    for row in ws.iter_rows(min_row=2, max_row=ws.max_row, min_col=3, max_col=3):
        for cell in row:
            user_list.append(cell.value)
    wb.close()
    # 전부 X로 초기화
    wb = openpyxl.load_workbook('temp.xlsx')
    ws = wb.active
    for row in ws.iter_rows(min_row=2, max_row=ws.max_row, min_col=1, max_col=4):
        row[3].value = "X"
    wb.save('temp.xlsx')
    wb.close()
    finish_list = []
    driver = _driver_init()
    for place, user in zip(place_list, user_list):
        url = f"https://map.naver.com/p/entry/place/{place}?placePath=/review"
        if place == None:
            continue
        is_exist = False
        for finish in finish_list:
            if finish[0] == url:
                reviews = finish[1]
                is_exist = True
                for review in reviews:
                    input_date_str = review.find('div', class_='D40bm')
                    if input_date_str is None:
                        continue
                    input_date_str = input_date_str.select_one('time').text
                    if len(input_date_str.split('.')) > 3:
                        break
                    input_month_day = input_date_str.split('.')[0:2]
                    input_month = int(input_month_day[0])
                    input_day = int(input_month_day[1])
                    
                    if input_month > current_date.month:
                        input_year = current_date.year - 1
                    else:
                        input_year = current_date.year
                        # 입력된 날짜 생성
                    try:
                        input_date = datetime(input_year, input_month, input_day)
                        month_difference = abs((current_date - input_date).days)
                    except:
                        month_difference = 31
                    # 월 차이 확인 (대략적으로 한 달을 30일로 계산)
                    user_name = review.find('span', class_='P9EZi')
                    if month_difference > 30:
                        wb = openpyxl.load_workbook('temp.xlsx')
                        ws = wb.active
                        for row in ws.iter_rows(min_row=2, max_row=ws.max_row, min_col=1, max_col=4):
                            if place == row[0].value and user_name.text == row[2].value:
                                row[3].value = "X"
                                break
                        wb.save('temp.xlsx')
                        wb.close()
                        break
                    if user == user_name.text:
                        wb = openpyxl.load_workbook('temp.xlsx')
                        ws = wb.active
                        for row in ws.iter_rows(min_row=2, max_row=ws.max_row, min_col=1, max_col=4):
                            if place == row[0].value and user_name.text == row[2].value:
                                row[3].value = "O"
                                break
                        wb.save('temp.xlsx')
                        wb.close()
        if is_exist:
            continue            
            
        driver.get(url)
        _custom_sleep(4,6)
        driver.switch_to.default_content()
        driver.switch_to.frame(driver.find_element(By.ID, "entryIframe"))
        
        # 최신순 클릭
        driver.find_elements(By.CLASS_NAME, 'RNGRq')[1].click()
        _custom_sleep(2,3)
        
        # 더보기 4번 클릭
        for _ in range(8):
            try:
                driver.find_element(By.CLASS_NAME, "TeItc").click()
                _custom_sleep(3,4)
            except:
                break
        
        # 리뷰 크롤링
        soup = BeautifulSoup(driver.page_source, 'html.parser')
        reviews = soup.find_all('li', class_='owAeM')
        for review in reviews:
            input_date_str = review.find('div', class_='D40bm')
            if input_date_str is None:
                continue
            input_date_str = input_date_str.select_one('time').text
            if len(input_date_str.split('.')) > 3:
                break
            input_month_day = input_date_str.split('.')[0:2]
            input_month = int(input_month_day[0])
            input_day = int(input_month_day[1])
            
            if input_month > current_date.month:
                input_year = current_date.year - 1
            else:
                input_year = current_date.year
                # 입력된 날짜 생성
            try:
                input_date = datetime(input_year, input_month, input_day)
                month_difference = abs((current_date - input_date).days)
            except:
                month_difference = 31
            # 월 차이 확인 (대략적으로 한 달을 30일로 계산)
            user_name = review.find('span', class_='P9EZi')
            if month_difference > 30:
                wb = openpyxl.load_workbook('temp.xlsx')
                ws = wb.active
                for row in ws.iter_rows(min_row=2, max_row=ws.max_row, min_col=1, max_col=4):
                    if place == row[0].value and user_name.text == row[2].value:
                        row[3].value = "X"
                        break
                wb.save('temp.xlsx')
                wb.close()
                break
            if user == user_name.text:
                wb = openpyxl.load_workbook('temp.xlsx')
                ws = wb.active
                for row in ws.iter_rows(min_row=2, max_row=ws.max_row, min_col=1, max_col=4):
                    if place == row[0].value and user_name.text == row[2].value:
                        row[3].value = "O"
                        break
                wb.save('temp.xlsx')
                wb.close()
        finish_list.append([url, reviews])
    driver.quit()

if __name__ == "__main__":
    main()
    os.system('msg * "완료"')


# 실행파일 만들기
# pyinstaller --onefile main.py