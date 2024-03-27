#셀레니움  기본시작
'''
새폴더 만들기
cd 새폴더
python -m venv venv
venv\Scripts\activate
pip install openpyxl selenium requests beautifulsoup4
pip install https://github.com/pyinstaller/pyinstaller/archive/develop.tar.gz
'''

# 셀레니움 기본 시작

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
def _custom_sleep(min=1, max=2.5):
    time.sleep(random.uniform(min, max))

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
    ws.auto_filter.ref = ws.dimensions
    ws.auto_filter.add_filter_column(0, ["1", "2", "3", "4", "5", "6", "7", "8", "9", "10"])
    ws.auto_filter.add_sort_condition("A2:A1000")

# 엑셀저장
def _save_excel(result):
    wb = openpyxl.Workbook()
    ws = wb.active
    ws.append(['이름1', '이름2'])
    for r in result:
        ws.append(r)

    _style_excel(ws)
    wb.save(f'result_{time.strftime("%Y%m%d_%H%M%S")}.xlsx')


def main():
    driver = _driver_init()
    driver.get("https://campaign.naver.com/puppymap/")
    _custom_sleep()

    maps = driver.find_elements(By.CLASS_NAME, "items")
    for m in maps:
        url = m.find_element(By.TAG_NAME, "a").get_attribute("href")
        # 새탭에서 열기
        driver.execute_script(f"window.open('{url}');")
        # 탭전환
        driver.switch_to.window(driver.window_handles[1])
        _custom_sleep(2, 3)
        # 작업
        

        driver.close()
        driver.switch_to.window(driver.window_handles[0])        
        _custom_sleep(2, 3)

    
    # driver 설명
    '''
    driver.find_element(By.ID, "query")
    driver.find_element(By.NAME, "query")
    driver.find_element(By.CLASS_NAME, "query")
    driver.find_element(By.CLASS_NAME, "query._search_input")

    driver.find_element(By.CSS_SELECTOR, "input#query")
    '''

    #bs4 설명
    '''

    html = driver.page_source
    soup = BeautifulSoup(html, 'html.parser')

    # find
    soup.find('div', id='id')
    soup.find('div', class_='class')
    soup.find('div', class_='class1 class2')
    soup.find('div', class_='class1 class2', id='id')

    # select
    soup.select('div.class')
    soup.select('div.class1.class2')
    soup.select('div.class1.class2#id')

    # find_all
    temp = soup.find_all('div', class_='class')
    for t in temp:
        print(t.text)

    # select_one
    temp = soup.select_one('div.class')
    '''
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