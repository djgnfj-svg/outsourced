# utf-8
'''
python -m venv venv
venv\Scripts\activate
pip install openpyxl selenium requests beautifulsoup4 pyinstaller
'''

import openpyxl

import requests
from selenium.webdriver.common.by import By
from bs4 import BeautifulSoup

import re
import os
import json
import time
import random
import openpyxl

from selenium import webdriver
from bs4 import BeautifulSoup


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

def _save_excel(result, file_root='./',file_name='result', tap_name='결과', date=True):
    if date:
        file_name = time.strftime("%Y%m%d_%H%M") + "_" + file_name
    if ".xlsx" not in file_name:
        file_name += '.xlsx'

    try:
        wb = openpyxl.load_workbook(file_root + file_name)
    except FileNotFoundError:
        wb = openpyxl.Workbook()

    if tap_name not in wb.sheetnames:
        ws = wb.create_sheet(tap_name)
        if 'Sheet' in wb.sheetnames:
            wb.remove(wb['Sheet'])
    else:
        ws = wb[tap_name]

    ws.append(['키워드', '검색량', '메인노출주제', '랭크'])
    for r in result:
        ws.append(r)
    
    # _style_excel(ws)
    wb.save(f'{file_root + file_name}')
    wb.close()

    message_box("알림", "엑셀 저장이 완료 되었습니다.")

def _custom_sleep(min=1, max=2.5):
    time.sleep(random.uniform(min, max))

def _get_secrets(name, file_name='user.json'):
    with open(file_name, 'r', encoding='utf-8') as f:
        token = json.load(f)[name]
    return token

def message_box(title, text):
    os.system(f'msg * "{title}" "{text}"')

def clean_text(text):
    return re.sub(r'[\\\/\?\*\[\]]+', '', text)

def get_text(soup, class_name):
    element = soup.find('span', {'class': class_name})
    return element.text if element is not None else ""

def _driver_init():
    from selenium import webdriver
    from selenium.webdriver.chrome.options import Options

    options = Options()
    options.add_argument("start-maximized")
    options.add_argument("disable-infobars")
    options.add_argument("--disable-extensions")
    options.add_argument("--incognito") 
    options.add_argument("--disable-blink-features=AutomationControlled")
    options.add_experimental_option("excludeSwitches", ["enable-automation"])
    options.add_experimental_option('useAutomationExtension', False)


    driver = webdriver.Chrome(options=options)
    driver.implicitly_wait(8)
    driver.maximize_window()
    _custom_sleep()
    return driver
def get_keywords_ids():
    wb = openpyxl.load_workbook('input.xlsx')
    ws = wb['Sheet1']
    keywords = []
    ids = []

    for row in ws.iter_rows(min_row=2, max_row=ws.max_row, min_col=1, max_col=2, values_only=True):
        if row[0] is not None:
            keywords.append(row[0])
        if row[1] is not None:
            ids.append(row[1])
    wb.close()
    return keywords, ids

def main():
    keywords, ids = get_keywords_ids()
    driver = _driver_init()
    headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/125.0.0.0 Safari/537.36',
    'Referer': 'http://www.surffing.net/',
    'Accept-Language': 'ko-KR,ko;q=0.9,en-US;q=0.8,en;q=0.7,ja;q=0.6,uz;q=0.5,zh-CN;q=0.4,zh;q=0.3'
    }
    rtn = []
    for keyword in keywords:
        url = f'http://www.surffing.net/keywordSearch?keyword={keyword}'
        response = requests.get(url, headers=headers)
        _custom_sleep(1, 3)
        soup = BeautifulSoup(response.text, 'html.parser')
        search_volume = soup.find_all('td')[1].text.strip()
        driver.get(f'https://search.naver.com/search.naver?where=nexearch&sm=top_sly.hst&fbm=0&acr=1&ie=utf8&query={keyword}')
        _custom_sleep(2, 6)
        temp_area1 = driver.find_elements(By.CLASS_NAME, 'sc_new._slog_visible')
        temp_area2 = driver.find_elements(By.CLASS_NAME, 'sc_new.sp_nreview._fe_view_root._prs_ugB_bsR')

        for temp1 in temp_area1:
            try :
                title = temp1.find_element(By.CLASS_NAME, 'fds-comps-header-headline.eReyuf3owEcgd4M81AUB').text
            except:
                continue
            tags = temp1.find_elements(By.CLASS_NAME, 'kUuaJoEhlgAvvYasLNEG.fds-info-inner-text')
            isup = False
            ranks = []
            for rank, tag in enumerate(tags):
                post_id = tag.get_attribute('href').split('/')[-1]
                for id in ids:
                    if id == post_id:
                        isup = True
                        ranks.append(rank+1)
            if isup:
                rank = ', '.join(map(str, ranks))
                rtn.append([keyword, search_volume, title, rank])
            else:
                rtn.append([keyword, search_volume, title, '-'])
                    


        for temp2 in temp_area2:
            title = temp2.find_element(By.CLASS_NAME, 'mod_title_area').text
            tags = temp2.find_elements(By.CLASS_NAME, 'user_thumb')
            isup = False
            ranks = []
            for rank, tag in enumerate(tags):
                post_id = tag.get_attribute('href').split('/')[-1]
                for id in ids:
                    if id == post_id:
                        isup = True
                        ranks.append(rank+1)
            if isup:
                rank = ', '.join(map(str, ranks))
                rtn.append([keyword, search_volume, title, rank])
            else:
                rtn.append([keyword, search_volume, title, '-'])
    _save_excel(rtn, file_name='result', date=True)

    driver.quit()

if __name__ == "__main__":
    main()

# 실행파일 만들기
# pyinstaller --onefile main.py