import time
import openpyxl
import os
import re

import time
import random
import openpyxl

from bs4 import BeautifulSoup

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.common.exceptions import NoSuchElementException
# 워크북 가져오기
regions = ["서울","부산","대구","인천","광주","대전","울산","세종","경기","강원","충북","충남","전북","전남","경북","경남","제주"]
# regions = ["서울"]

def _custom_sleep(min=1, max=2.2):
    time.sleep(random.uniform(min, max))
def _driver_init():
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
    return driver


def search_data(driver: webdriver.Chrome, comfuny_name: str, ceo_name: str):
    driver.get("https://www.kosca.or.kr/KS/KS020101.asp?area=00&Val=")
    comfuny_name = re.sub(r"\(주\)|\(유\)|\(합\)|주식회사|유한회사", "", comfuny_name)
    comfuny_name = re.sub(r"[^a-zA-Z0-9가-힣]", "", comfuny_name)
    comfuny_name = re.sub(r"[a-zA-Z]", "", comfuny_name)

    
    driver.find_element(By.XPATH, "/html/body/table[3]/tbody/tr[1]/td/table/tbody/tr/td[2]/table/tbody/tr/td/table/tbody/tr/td/table/tbody/tr[2]/td/table/tbody/tr[3]/td/table/tbody/tr/td/table/tbody/tr/td/form/table[1]/tbody/tr/td/table/tbody/tr[3]/td[2]/input").send_keys(comfuny_name)
    _custom_sleep()
    try:
        driver.find_element(By.XPATH, '/html/body/table[3]/tbody/tr[1]/td/table/tbody/tr/td[2]/table/tbody/tr/td/table/tbody/tr/td/table/tbody/tr[2]/td/table/tbody/tr[3]/td/table/tbody/tr/td/table/tbody/tr/td/form/table[2]/tbody/tr/td[1]/input').click()
    except:
        return 0
    _custom_sleep()
    page = 1
    while True:
        comfunis = driver.find_elements(By.XPATH, '/html/body/table[3]/tbody/tr[1]/td/table/tbody/tr/td[2]/table/tbody/tr/td/table/tbody/tr/td/table/tbody/tr[2]/td/table/tbody/tr[3]/td/table/tbody/tr/td/table/tbody/tr/td/table[2]/tbody/tr/td/table/tbody/tr')[1:]
        if not comfunis:
            return 0
        number = 1
        for comfuni in comfunis:
            if ceo_name != comfuni.find_element(By.XPATH, 'td[2]').text:
                continue
            comfuni.click()
            _custom_sleep()
            soup = BeautifulSoup(driver.page_source, 'html.parser')
            if soup.find('font', face='Arial'):
                number = "오류 링크 : " + driver.current_url
            else:
                number = driver.find_element(By.XPATH, '/html/body/table[3]/tbody/tr[1]/td/table/tbody/tr/td[2]/table/tbody/tr/td/table/tbody/tr/td/table/tbody/tr[2]/td/table/tbody/tr[3]/td/table/tbody/tr/td/table/tbody/tr/td/table[5]/tbody/tr[2]/td[2]').text
            if number == "세부공종":
                number = driver.find_element(By.XPATH, '/html/body/table[3]/tbody/tr[1]/td/table/tbody/tr/td[2]/table/tbody/tr/td/table/tbody/tr/td/table/tbody/tr[2]/td/table/tbody/tr[3]/td/table/tbody/tr/td/table/tbody/tr/td/table[6]/tbody/tr[2]/td[2]').text
            if number == "세부공종":
                number = driver.find_element(By.XPATH, '/html/body/table[3]/tbody/tr[1]/td/table/tbody/tr/td[2]/table/tbody/tr/td/table/tbody/tr/td/table/tbody/tr[2]/td/table/tbody/tr[3]/td/table/tbody/tr/td/table/tbody/tr/td/table[7]/tbody/tr[2]/td[2]').text
            if number == "세부공종":
                number = driver.find_element(By.XPATH, '/html/body/table[3]/tbody/tr[1]/td/table/tbody/tr/td[2]/table/tbody/tr/td/table/tbody/tr/td/table/tbody/tr[2]/td/table/tbody/tr[3]/td/table/tbody/tr/td/table/tbody/tr/td/table[8]/tbody/tr[2]/td[2]').text
            if number == "세부공종":
                number = driver.find_element(By.XPATH, '/html/body/table[3]/tbody/tr[1]/td/table/tbody/tr/td[2]/table/tbody/tr/td/table/tbody/tr/td/table/tbody/tr[2]/td/table/tbody/tr[3]/td/table/tbody/tr/td/table/tbody/tr/td/table[9]/tbody/tr[2]/td[2]').text
            if number == "세부공종":
                number = driver.find_element(By.XPATH, '/html/body/table[3]/tbody/tr[1]/td/table/tbody/tr/td[2]/table/tbody/tr/td/table/tbody/tr/td/table/tbody/tr[2]/td/table/tbody/tr[3]/td/table/tbody/tr/td/table/tbody/tr/td/table[10]/tbody/tr[2]/td[2]').text
            break
        if number == 1:
            page += 1
            new_url = driver.current_url.replace(f"&PZ={page-1}", f"&PZ={page}")
            driver.get(new_url)
            _custom_sleep(3,5)
        else:
            break
    
    _custom_sleep(3,4)
    return number
    
    
if __name__ == "__main__":
    driver = _driver_init()
    for region in regions:
        file = f"{region}_결과.xlsx"
        if not os.path.exists(file):
            print(f"{region}_결과.xlsx 파일이 존재하지 않습니다.")
            continue
        wb = openpyxl.load_workbook(file)
        ws = wb.active

        # 5행의 데이터를 읽어온다.
        for i, row in enumerate(ws.iter_rows(min_row=2, max_row=ws.max_row, max_col=5, values_only=True), start=2):
            # 5행의 데이터를 읽어온다.
            if row[4] is not None:
                if "오류" in row[4]:
                    try:
                       now_num = search_data(driver, row[0], row[1])
                    except:
                        now_num = 2
                    if now_num == 0:
                        now_num = "오류 링크 : 검색결과가 없습니다."
                    elif now_num == 1:
                        now_num = "오류 직접검색해야함"
                    elif now_num == 2:
                        now_num = "알수없는 오류"
                    # 5행의 값을 변경한다.
                    ws.cell(row=i, column=5, value=now_num)
                    wb.save(file)
        wb.close()
        time.sleep(1)