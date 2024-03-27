
'''
python -m venv venv
venv\Scripts\activate
pip install openpyxl selenium requests beautifulsoup4 pyinstaller
'''

import time
import random
import openpyxl

from selenium import webdriver
from selenium.webdriver.common.by import By

def _driver_init():
    options = webdriver.ChromeOptions()
    
    # options.add_argument("headless")
    options.add_experimental_option("excludeSwitches", ["enable-logging"])
    options.add_argument("disable-gpu")
    options.add_experimental_option('useAutomationExtension', False)

    driver = webdriver.Chrome(options=options)

    driver.implicitly_wait(8)
    driver.maximize_window()
    return driver

# 커스텀 함수
def _custom_sleep(min=1, max=1.5):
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
    ws.append(['이름', '내용', '별점'])
    for r in result:
        ws.append(r)

    _style_excel(ws)
    wb.save(f'result_{time.strftime("%Y%m%d_%H%M%S")}.xlsx')


def main():
    driver = _driver_init()
    driver.get("https://www.musinsa.com/app/goods/3143030")
    _custom_sleep()
    
    rtn = []

    review_kind = driver.find_element(By.CLASS_NAME, 'snb').find_elements(By.TAG_NAME, 'li')
    for kind in review_kind:
        kind.click()
        _custom_sleep()
        now_page = 1
        try :
            max_page = driver.find_element(By.CLASS_NAME, 'box_page_msg').text
        except:
            # os.system('msg * "리뷰가 없습니다."')
            break
        max_page = int(max_page.split(' ')[0])
        while True:
            reviews = driver.find_elements(By.CLASS_NAME, "review-list")
            for review in reviews:
                name = review.find_element(By.CLASS_NAME, "review-profile__name").text
                content = review.find_element(By.CLASS_NAME, "review-contents__text").text  
                stars = review.find_element(By.CLASS_NAME, 'review-list__rating__active').get_attribute('style')
                stars = stars.split(':')[1].split('%')[0]
                star = int(stars) / 20
                print(name,"\n", content, "\n", star)
                rtn.append([name, content, star])
            if now_page == max_page:
                break
            pages = driver.find_element(By.CLASS_NAME, 'pagination.textRight').find_element(By.CLASS_NAME, 'wrapper').find_elements(By.TAG_NAME, 'a')
            for page in pages:
                if page.text == str(now_page + 1):
                    page.click()
                    break
            else:
                driver.find_element(By.CLASS_NAME, 'fa.fa-angle-right.paging-btn.btn.next').click()
            now_page += 1
            _custom_sleep()

    _save_excel(rtn)
    driver.quit()
if __name__ == "__main__":
    main()