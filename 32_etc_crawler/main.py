#셀레니움  기본시작
'''
새폴더 만들기
cd 새폴더
python -m venv venv
venv\Scripts\activate
pip install openpyxl selenium requests beautifulsoup4 pyinstaller
pip install https://github.com/pyinstaller/pyinstaller/archive/develop.tar.gz
'''

# 셀레니움 기본 시작

path = 'M16.625 17.5C14.8889 17.5 13.1736 17.1215 11.4792 16.3646C9.78472 15.6076 8.24306 14.5347 6.85417 13.1458C5.46528 11.7569 4.39236 10.2153 3.63542 8.52083C2.87847 6.82639 2.5 5.11111 2.5 3.375C2.5 3.125 2.58333 2.91667 2.75 2.75C2.91667 2.58333 3.125 2.5 3.375 2.5H6.75C6.94444 2.5 7.11806 2.56597 7.27083 2.69792C7.42361 2.82986 7.51389 2.98611 7.54167 3.16667L8.08333 6.08333C8.11111 6.30556 8.10417 6.49306 8.0625 6.64583C8.02083 6.79861 7.94444 6.93056 7.83333 7.04167L5.8125 9.08333C6.09028 9.59722 6.42014 10.0938 6.80208 10.5729C7.18403 11.0521 7.60417 11.5139 8.0625 11.9583C8.49306 12.3889 8.94444 12.7882 9.41667 13.1562C9.88889 13.5243 10.3889 13.8611 10.9167 14.1667L12.875 12.2083C13 12.0833 13.1632 11.9896 13.3646 11.9271C13.566 11.8646 13.7639 11.8472 13.9583 11.875L16.8333 12.4583C17.0278 12.5139 17.1875 12.6146 17.3125 12.7604C17.4375 12.9062 17.5 13.0694 17.5 13.25V16.625C17.5 16.875 17.4167 17.0833 17.25 17.25C17.0833 17.4167 16.875 17.5 16.625 17.5ZM5.02083 7.5L6.39583 6.125L6.04167 4.16667H4.1875C4.25694 4.73611 4.35417 5.29861 4.47917 5.85417C4.60417 6.40972 4.78472 6.95833 5.02083 7.5ZM12.4792 14.9583C13.0208 15.1944 13.5729 15.3819 14.1354 15.5208C14.6979 15.6597 15.2639 15.75 15.8333 15.7917V13.9583L13.875 13.5625L12.4792 14.9583Z'

# 셀레니움 기본 드리이버 초기화
import time
import random
import json
import openpyxl

from bs4 import BeautifulSoup

from selenium import webdriver
from selenium.webdriver.common.by import By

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

# 커스텀 함수
def _custom_sleep(min=2, max=3):
    time.sleep(random.uniform(min, max))

def _get_secrets(name):
    with open('user.json', 'r', encoding='utf-8') as f:
        token = json.load(f)[name]
    return token

# 엑셀스타일
def _style_excel(ws):
    # for row in ws.iter_rows(min_row=2, max_row=ws.max_row, min_col=8, max_col=9):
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
def _save_excel(result, page):
    wb = openpyxl.Workbook()
    ws = wb.active
    ws.append(['주제', '제목', '위치', '연락처', '작업형태', '최소 발주수량', '상시 근로자수', '월 평균 생산량', '주요 거래 채널', '주요품목'])
    for r in result:
        ws.append(r)

    _style_excel(ws)
    wb.save(f'result_{str(page)}.xlsx')


def main():
    driver = _driver_init()
    driver.get("https://osle.co.kr/search/factorylist")
    _custom_sleep()
    rtn = []
    
    now_page = 0
    while True:
        if now_page == 68:
            break
        paging = driver.find_element(By.CLASS_NAME, "paging").find_elements(By.TAG_NAME, "p")
        for page in paging:
            if page.text == str(now_page):
                page.click()
                _custom_sleep(8,11)
                break
        else:
            paging[-1].click()
            _custom_sleep(8,11)
            continue

        card_count = 0 if now_page == 1 else 18
        while True:
            cards = driver.find_elements(By.CLASS_NAME, "card.pointer")
            try :
                card = cards[card_count]
            except IndexError:
                break
            card.click()
            _custom_sleep()
            html = driver.page_source
            soup = BeautifulSoup(html, 'html.parser')
            temp = soup.find('div', class_='head-content-work')
            if temp is None:
                driver.back()
                _custom_sleep(8,11)
                card_count += 1
                continue
            topic = soup.find('div', class_='head-content-work').find('p').text
            title = soup.find('div', class_='head-content-name').find('p').text
            location = soup.find('div', class_='head-content-address').find('p').text

            #info
            infos = soup.find_all('div', class_='body-info-row')
            work_type, min_order, worker, production, channel, item = '', '', '', '', '', ''
            for info in infos:
                key = info.find('p', class_='name').text
                value = info.find('div', class_='body-info-row-list').text
                if '작업 형태' in key:
                    work_type = value
                elif '최소 발주 수량' in key:
                    min_order = value
                elif '상시 근로자 수' in key:
                    worker = value
                elif '월 평균 생산량' in key:
                    production = value
                elif '주요 거래 채널' in key:
                    channel = value
            
            # 주요품목
            items = soup.find_all('div', class_='factory-details-body-title')
            main_product = ''
            for item in items:
                if item.text == '주요 품목':
                    main_product = soup.find('div', class_='body-item').text
                    
            # Selenium을 사용하여 해당 요소를 클릭합니다.
            element = driver.find_elements(By.CLASS_NAME, 'icons-wrap')
            if len(element) == 2:
                element = element[0]
            elif len(element) == 3:
                element = element[1]
            element.click()
            _custom_sleep()
            soup2 = BeautifulSoup(driver.page_source, 'html.parser')
            comtact = ''
            if soup2.find('p', class_='content-telnum') is not None:
                comtact = soup2.find('p', class_='content-telnum').text
            # driver.find_element(By.CLASS_NAME, "close").click()
            rtn.append([topic, title, location, comtact, work_type, min_order, worker, production, channel, main_product])
            driver.back()
            _custom_sleep(8,11)
            # 마우스 휠 내리기
            driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
            _custom_sleep()
            card_count += 1
        _save_excel(rtn, now_page)
        try:
            paging = driver.find_element(By.CLASS_NAME, "paging").find_elements(By.TAG_NAME, "p")
            for page in paging:
                if page.text == str(now_page):
                    page.click()
                    now_page += 1
                    break
            else:
                paging[-1].click()
                now_page += 1
        except Exception:
            break
        _custom_sleep(5,8)
        # TODO : TEST
    driver.quit()
if __name__ == "__main__":
    main()


# 실행파일 만들기
# pyinstaller --onefile --noconsole main.py
## 드라이버 포함일떄
# pyinstaller --onefile --noconsole --add-binary "chromedriver.exe;." main.py

# 실행파일 테스트
# pyinstaller --onefile --noconsole --debug=all main.py