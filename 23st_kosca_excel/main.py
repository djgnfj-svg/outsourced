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
import openpyxl

from bs4 import BeautifulSoup

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.common.exceptions import NoSuchElementException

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
def _custom_sleep(min=1, max=2.2):
    time.sleep(random.uniform(min, max))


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
def _save_excel(result, page):
    wb = openpyxl.Workbook()
    ws = wb.active
    ws.append(['상호', '대표자', '주소', '업종', '전화번호'])
    for r in result:
        ws.append(r)

    _style_excel(ws)
    wb.save(f'경기_{page}.xlsx')


def main():
    driver = _driver_init()
    driver.get("https://www.kosca.or.kr/KS/KS020101.asp?area=00&Val=")
    _custom_sleep()
    temp = driver.find_element(By.XPATH, '/html/body/table[3]/tbody/tr[1]/td/table/tbody/tr/td[2]/table/tbody/tr/td/table/tbody/tr/td/table/tbody/tr[2]/td/table/tbody/tr[3]/td/table/tbody/tr/td/table/tbody/tr/td/form/table[1]/tbody/tr/td/table/tbody/tr[5]/td[2]/select/option[10]')
    temp.click()
    _custom_sleep()

    search = driver.find_element(By.XPATH, '/html/body/table[3]/tbody/tr[1]/td/table/tbody/tr/td[2]/table/tbody/tr/td/table/tbody/tr/td/table/tbody/tr[2]/td/table/tbody/tr[3]/td/table/tbody/tr/td/table/tbody/tr/td/form/table[2]/tbody/tr/td[1]/input')
    search.click()

    _custom_sleep(9000,9000)

    now_page = 32
    if now_page == 1:
        is_next = False
    else:
        is_next = True
    while True:
        rtn = []
        comfuni_count = 1
        while True:
            comfunis = driver.find_elements(By.XPATH, '/html/body/table[3]/tbody/tr[1]/td/table/tbody/tr/td[2]/table/tbody/tr/td/table/tbody/tr/td/table/tbody/tr[2]/td/table/tbody/tr[3]/td/table/tbody/tr/td/table/tbody/tr/td/table[2]/tbody/tr/td/table/tbody/tr')
            try:
                comfuni = comfunis[comfuni_count]
            except IndexError:
                break
            company_name = comfuni.find_element(By.XPATH, 'td[1]').text
            representative = comfuni.find_element(By.XPATH, 'td[2]').text
            address = comfuni.find_element(By.XPATH, 'td[3]').text
            industry = comfuni.find_element(By.XPATH, 'td[4]').text
            comfuni.click()
            _custom_sleep(2,2.5)
            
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
            driver.back()
            _custom_sleep()
            comfuni_count += 1
            rtn.append([company_name, representative, address, industry, number])
        _save_excel(rtn, now_page)
        if is_next:
            pages = driver.find_elements(By.XPATH, '/html/body/table[3]/tbody/tr[1]/td/table/tbody/tr/td[2]/table/tbody/tr/td/table/tbody/tr/td/table/tbody/tr[2]/td/table/tbody/tr[3]/td/table/tbody/tr/td/table/tbody/tr/td/table[3]/tbody/tr/td/font/table/tbody/tr/td[1]/a')
        else :
            pages = driver.find_elements(By.XPATH, '/html/body/table[3]/tbody/tr[1]/td/table/tbody/tr/td[2]/table/tbody/tr/td/table/tbody/tr/td/table/tbody/tr[2]/td/table/tbody/tr[3]/td/table/tbody/tr/td/table/tbody/tr/td/table[3]/tbody/tr/td/font/table/tbody/tr/td[3]/a')
        for page in pages:
            page_text=page.text.replace('[', '').replace(']', '')
            if page_text == str(now_page + 1):
                page.click()
                _custom_sleep()
                now_page += 1
                break
        else:
            #첫페이지
            if is_next:
                driver.find_element(By.XPATH, '/html/body/table[3]/tbody/tr[1]/td/table/tbody/tr/td[2]/table/tbody/tr/td/table/tbody/tr/td/table/tbody/tr[2]/td/table/tbody/tr[3]/td/table/tbody/tr/td/table/tbody/tr/td/table[3]/tbody/tr/td/font/table/tbody/tr/td[2]/a/img').click()
                now_page += 1
                is_next = False
            else:
                try :
                    driver.find_element(By.XPATH, '/html/body/table[3]/tbody/tr[1]/td/table/tbody/tr/td[2]/table/tbody/tr/td/table/tbody/tr/td/table/tbody/tr[2]/td/table/tbody/tr[3]/td/table/tbody/tr/td/table/tbody/tr/td/table[3]/tbody/tr/td/font/table/tbody/tr/td[4]/a/img').click()
                    now_page += 1
                except NoSuchElementException:
                    break
            _custom_sleep(3,4)
    driver.quit()
if __name__ == "__main__":
    main()


# 실행파일 만들기
# pyinstaller --onefile --noconsole main.py
## 드라이버 포함일떄
# pyinstaller --onefile --noconsole --add-binary "chromedriver.exe;." main.py

# 실행파일 테스트
# pyinstaller --onefile --noconsole --debug=all main.py