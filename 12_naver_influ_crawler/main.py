from urllib.parse import urlparse

import openpyxl
import time
import random

from selenium import webdriver
from selenium.webdriver.common.by import By

def _driver_init():
    options = webdriver.ChromeOptions()
    options.add_experimental_option("excludeSwitches", ["enable-logging"])

    driver = webdriver.Chrome(options=options)
    driver.implicitly_wait(5)
    driver.maximize_window()
    return driver

# 커스텀 함수
def _custom_sleep(min=2, max=4):
    time.sleep(random.uniform(min, max))

def _style_excel(ws):
    for row in ws.iter_rows(min_row=2, max_row=ws.max_row, min_col=2, max_col=3):
        for cell in row:
            cell.hyperlink = cell.value
            cell.style = "Hyperlink"
    for row in ws.iter_rows(min_row=1, max_row=ws.max_row):
        for cell in row:
            cell.border = openpyxl.styles.Border(left=openpyxl.styles.Side(style='thin'), right=openpyxl.styles.Side(style='thin'), top=openpyxl.styles.Side(style='thin'), bottom=openpyxl.styles.Side(style='thin'))
    ws.auto_filter.ref = ws.dimensions
    ws.auto_filter.add_filter_column(0, ["1", "2", "3", "4", "5", "6", "7", "8", "9", "10"])
    ws.auto_filter.add_sort_condition("A2:A1000")

def _save_excel(result):
    wb = openpyxl.Workbook()
    sheet = wb.active
    sheet.append(['블로그명', 'URL', '이메일'])
    for r in result:
        sheet.append(r)
    _style_excel(sheet)
    wb.save('result.xlsx')


def main(driver:webdriver.Chrome):
    last = 0
    count = 0
    rtn = []
    while True:
        temp = driver.find_elements(By.XPATH, '//*[@id="TOPIC"]/div[2]/div')[last:]
        for i, post in enumerate(temp):
            count += 1

            blog_name = post.find_element(By.XPATH, 'div/a[2]').text
            url = post.find_element(By.XPATH, 'div/a[1]').get_attribute('href')
            email = urlparse(post.find_element(By.XPATH, 'div/a[1]').get_attribute('href')).path.split('/')[1] + "@" + "naver.com"

            rtn.append([blog_name, url, email])
        try:
            driver.find_element(By.CLASS_NAME, 'CollectionTopic__btn_more___dzWOi').click()
            _custom_sleep(3,4)
        except:
            break
        last += i+1

    _save_excel(rtn)


if __name__ == '__main__':
    driver = _driver_init()
    driver.get('https://in.naver.com/discover/135969005989696')
    _custom_sleep()
    main(driver)
    _custom_sleep()
    driver.quit()