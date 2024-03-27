import time
import random
import openpyxl

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.common.exceptions import NoSuchElementException, ElementNotInteractableException

from bs4 import BeautifulSoup

'''
python -m venv venv
venv\Scripts\activate
pip install openpyxl selenium requests beautifulsoup4
'''

def _driver_init():
    options = webdriver.ChromeOptions()
    options.add_experimental_option("excludeSwitches", ["enable-logging"])
    options.add_argument("disable-gpu")

    driver = webdriver.Chrome(options=options)
    driver.implicitly_wait(8)
    driver.maximize_window()
    return driver

# 커스텀 함수
def _custom_sleep(min=1, max=2):
    time.sleep(random.uniform(min, max))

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
    ws.append(['닉네임', '별점', '날짜', '내용', '상품옵션'])
    for r in result:
        ws.append(r)

    _style_excel(ws) # 스타일을 적용하는 함수가 필요하다면 이 부분을 주석 해제하세요.
    wb.save(f'리뷰분석_{time.strftime("%Y%m%d_%H%M%S")}.xlsx')
def clean_text(text):
    if text is None:
        return ''
    return ''.join(c for c in text if isinstance(c, str) and (c.isprintable() or c.isspace()))

def main():
    url = 'https://brand.naver.com/iope/products/5548614896'

    is_brand = False
    if "brand.naver.com" in url:
        is_brand = True

    driver = _driver_init()
    driver.get(url)
    _custom_sleep()

    driver.find_element(By.CSS_SELECTOR, '._11xjFby3Le.N\\=a\\:tab\\.review').click()
    _custom_sleep()
    driver.find_element(By.CSS_SELECTOR, '._10_10Mjj1x.N\\=a\\:rvs\\.srecent').click()
    _custom_sleep()

    rtn = []
    new_page = 1
    while True:
        reviews = driver.find_elements(By.CLASS_NAME, 'BnwL_cs1av')
        for review in reviews:
            outer_html = review.get_attribute('innerHTML')
            # BeautifulSoup 객체를 생성합니다.
            soup = BeautifulSoup(outer_html, 'html.parser')

            nickname = clean_text(soup.select_one('.iWGqB6S4Lq ._2L3vDiadT9').text)
            star = clean_text(soup.select_one('._15NU42F3kT').text)
            date = clean_text(soup.select_one('.iWGqB6S4Lq span._2L3vDiadT9').text)
            content = clean_text(soup.select_one('._3z6gI4oI6l ._1kMfD5ErZ6').text)
            product_element = soup.select_one('._2FXNMst_ak')
            product = clean_text(product_element.contents[0]) if product_element and product_element.contents else None

            rtn.append([nickname, star, date, content, product])
        try :
            pages = driver.find_elements(By.CSS_SELECTOR, '.UWN4IvaQza.N\\=a\\:rvs\\.page')
        except NoSuchElementException as e:
            break
        for page in pages:
            if page.text == str(new_page + 1):
                page.click()
                new_page += 1
                _custom_sleep()
                break
        else:
            if is_brand:
                try:
                    driver.find_element(By.CLASS_NAME, 'fAUKm1ewwo._2Ar8-aEUTq._nlog_click._nlog_impression_element').click()
                    _custom_sleep()
                    new_page += 1
                    continue
                except ElementNotInteractableException as e:
                    break
            break
                
    _save_excel(rtn)
    driver.quit()

if __name__ == "__main__":
    main()