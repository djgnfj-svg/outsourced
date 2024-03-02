#셀레니움  기본시작
'''
새폴더 만들기
cd 새폴더
python -m venv venv
venv\Scripts\activate
pip install openpyxl selenium pyinstaller pyside6 requests beautifulsoup4
'''

# 셀레니움 기본 시작

# 셀레니움 기본 드리이버 초기화
import time
import random
from bs4 import BeautifulSoup
import openpyxl
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
import os


def _driver_init():
    user_data = _get_secrets('Chrome')

    options = webdriver.ChromeOptions()
    options.add_experimental_option("excludeSwitches", ["enable-logging"])
    options.add_argument("disable-gpu")

    # 유저 데이터 로드
    options.add_argument(f"user-data-dir={user_data}")

    driver = webdriver.Chrome(options=options)
    driver.maximize_window()

    driver.implicitly_wait(10)
    return driver

# 커스텀 함수
def _custom_sleep(min=2, max=4):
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
    # ws.auto_filter.ref = ws.dimensions
    # ws.auto_filter.add_filter_column(0, ["1", "2", "3", "4", "5", "6", "7", "8", "9", "10"])
    # ws.auto_filter.add_sort_condition("A2:A1000")

# 엑셀저장
def _save_excel(result):
    wb = openpyxl.load_workbook('result.xlsx', read_only=False)
    ws = wb.active
    # 덮어쓰기 시에 기존 데이터 삭제
    for i, r in enumerate(result, start=2):
        for j, v in enumerate(r, start=3):
            if ws.cell(i, j).value:
                ws.cell(i, j).value = None
            ws.cell(i, j, v)
    _style_excel(ws)
    wb.save('result.xlsx')
    wb.close()


def main():
    driver = _driver_init()
    driver.get("https://blogdex.space/blog-index")
    _custom_sleep()
    # 엑셀 읽어오기
    # 2번셀 
    wb = openpyxl.load_workbook('result.xlsx')
    ws = wb.active
    # 2번셀만 읽어오기
    urls = []
    for row in ws.iter_rows(min_row=2, max_row=ws.max_row, min_col=2, max_col=2):
        for cell in row:
            urls.append(cell.value)
    wb.close()

    rtn = []
    for url in urls:
        if not url:
            continue
        if url is None:
            continue
        input_area = driver.find_element(By.CLASS_NAME, "chakra-input.css-jv515o")
        input_area.clear()
        _custom_sleep(0.5,1.5)
        input_area.send_keys(url)
        _custom_sleep(0.5,1.5)
        input_area.send_keys(u'\ue007')
        _custom_sleep(4.5,5.5)

        soup = BeautifulSoup(driver.page_source, 'html.parser')
        title_error = soup.find('p', {'class': 'chakra-text css-ooeywe'})
        if title_error:
            rtn.append(["None", "None", "None", "None", "None", "None", "None", "None", "None", "None", "None", 'None'])
            continue
        # 갱신 할지말지
        last_updated = driver.find_element(By.XPATH, '//*[@id="__next"]/div[2]/div[2]/div[2]/div[2]/div[2]/div/div[1]/div/div[2]/div/div[2]/p[2]').text

        if '시간' in last_updated or '분' in last_updated:
            pass
        elif '일' in last_updated and int(last_updated.split('일')[0]) > 7:
            driver.find_element(By.XPATH, '//*[@id="__next"]/div[2]/div[2]/div[2]/div[2]/div[2]/div/div[1]/div/div[2]/div/div[1]/button').click()
            _custom_sleep(5,6)
        elif '개월' in last_updated or '년' in last_updated:
            driver.find_element(By.XPATH, '//*[@id="__next"]/div[2]/div[2]/div[2]/div[2]/div[2]/div/div[1]/div/div[2]/div/div[1]/button').click()
            _custom_sleep(5,6)

        last_updated = driver.find_element(By.XPATH, '//*[@id="__next"]/div[2]/div[2]/div[2]/div[2]/div[2]/div/div[1]/div/div[2]/div/div[2]/p[2]').text
        blogname = driver.find_element(By.XPATH, '//*[@id="__next"]/div[2]/div[2]/div[2]/div[2]/div[2]/div/div[2]/div[1]/div[1]/div/div/div/p').text
        created = driver.find_element(By.XPATH, '//*[@id="__next"]/div[2]/div[2]/div[2]/div[2]/div[2]/div/div[2]/div[1]/div[3]/div/div/p').text
        total_visits = driver.find_element(By.XPATH, '//*[@id="__next"]/div[2]/div[2]/div[2]/div[2]/div[2]/div/div[2]/div[1]/div[5]/div/div/p').text
        total_posts = driver.find_element(By.XPATH, '//*[@id="__next"]/div[2]/div[2]/div[2]/div[2]/div[2]/div/div[4]/div[1]/div/div/p').text
        total_subscribers = driver.find_element(By.XPATH, '//*[@id="__next"]/div[2]/div[2]/div[2]/div[2]/div[2]/div/div[6]/div[1]/div/div/p').text
        blog_index = driver.find_element(By.CLASS_NAME, 'css-cuhpa6').find_elements(By.TAG_NAME, 'text')[2].text
        topic_index = driver.find_element(By.XPATH, '//*[@id="__next"]/div[2]/div[2]/div[2]/div[2]/div[2]/div/div[2]/div[3]/div[1]/div/div/p').text
        total_index = driver.find_element(By.XPATH, '//*[@id="__next"]/div[2]/div[2]/div[2]/div[2]/div[2]/div/div[2]/div[3]/div[3]/div/div/p').text
        highest_index = driver.find_element(By.XPATH, '//*[@id="__next"]/div[2]/div[2]/div[2]/div[2]/div[2]/div/div[2]/div[3]/div[5]/div/div/p').text
        blog_topic = driver.find_element(By.XPATH, '//*[@id="__next"]/div[2]/div[2]/div[2]/div[2]/div[2]/div/div[4]/div[5]/div/div/p').text
        optimization_figure = driver.find_element(By.XPATH, '//*[@id="__next"]/div[2]/div[2]/div[2]/div[2]/div[2]/div/div[8]/div/div[2]/div[1]/p').text

        rtn.append([blogname, created, total_visits, total_posts, total_subscribers, blog_index, topic_index, total_index, highest_index, blog_topic, optimization_figure, last_updated])
    _save_excel(rtn)
    driver.quit()

if __name__ == "__main__":
    main()


# 실행파일 만들기
# pyinstaller --onefile --noconsole main.py
## 드라이버 포함일떄
# pyinstaller --onefile --noconsole --add-binary "chromedriver.exe;." main.py

# 실행파일 테스트
# pyinstaller --onefile --noconsole --debug=all main.py