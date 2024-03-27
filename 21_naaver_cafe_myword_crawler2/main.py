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
import openpyxl
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.common.exceptions import NoSuchElementException
from bs4 import BeautifulSoup, NavigableString

def _driver_init():
    user_data = _get_secrets('Chrome')

    options = webdriver.ChromeOptions()
    options.add_argument(f"--user-data-dir={user_data}")
    options.add_experimental_option("excludeSwitches", ["enable-logging"])
    options.add_argument("disable-gpu")
    # options.add_argument("headless")

    driver = webdriver.Chrome(options=options)
    driver.implicitly_wait(8)
    driver.maximize_window()
    return driver

# 커스텀 함수
def _custom_sleep(min=2, max=3):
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
    ws.auto_filter.ref = ws.dimensions
    ws.auto_filter.add_filter_column(0, ["1", "2", "3", "4", "5", "6", "7", "8", "9", "10"])
    ws.auto_filter.add_sort_condition("A2:A1000")

# 엑셀저장
def _save_excel(result):
    wb = openpyxl.Workbook()
    ws = wb.active
    ws.append(['날짜', '제목', 'URL',  '본문', '이미지'])
    for r in result:
        ws.append(r)

    _style_excel(ws)
    wb.save('chiu3.xlsx')


def main():
    driver = _driver_init()
    driver.get('https://cafe.naver.com/sundreamd')
    _custom_sleep()
    driver.find_element(By.XPATH, '//*[@id="cafe-info-data"]/ul/li[2]/button').click()
    _custom_sleep()
    driver.find_element(By.XPATH, '//*[@id="ia-action-data"]/div[2]/ul/li[3]/em/a').click()
    _custom_sleep(3,4)
    rtn = []
    now_page = 1
    driver.switch_to.frame('cafe_main')
    while True:
        # iframe으로 변경
        my_write_list = driver.find_elements(By.XPATH, '//*[@id="app"]/div/div[2]/table/tbody/tr')
        for my in my_write_list:
            date = my.find_element(By.XPATH, './td[2]').text
            title = my.find_element(By.XPATH, './td[1]/div[3]/div/a').text
            
            url = my.find_element(By.XPATH, './td[1]/div[3]/div/a').get_attribute('href')
            driver.execute_script(f'window.open("{url}");')
            driver.switch_to.window(driver.window_handles[1])
            _custom_sleep(4, 5)
            driver.switch_to.frame('cafe_main')

            article_element = driver.find_element(By.CLASS_NAME, 'article_viewer')
            article_text = article_element.text
            _custom_sleep(2,3)
            images = article_element.find_elements(By.TAG_NAME, 'img')
            image_links = [img.get_attribute('src') for img in images]

            driver.close()
            driver.switch_to.window(driver.window_handles[0])
            _custom_sleep(2,3)
            driver.switch_to.frame('cafe_main')

            rtn.append([date, title, url, article_text, '\n'.join(image_links)])
        try:
            # 다음페이지
            pages = driver.find_elements(By.XPATH, '//*[@id="app"]/div/div[4]/div/button')
            for page in pages:
                if page.text == str(now_page + 1):
                    page.click()
                    now_page += 1
                    break 
            else:
                try:
                    driver.find_element(By.CLASS_NAME, 'btn.type_next').click()
                    now_page += 1
                except NoSuchElementException:
                    break
            _custom_sleep()
        except:
            break
    driver.switch_to.default_content()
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