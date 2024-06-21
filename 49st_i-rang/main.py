'''
python -m venv venv
venv\Scripts\activate
pip install selenium requests beautifulsoup4 openpyxl
'''

import re
import time
import random
import requests
import openpyxl

from selenium import webdriver
from selenium.webdriver.common.by import By
from bs4 import BeautifulSoup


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

    ws.append(['article', 'location', 'description', 'interest', 'photos', 'likes', 'collections', 'photo_num', 'published', 'date', 'photo_location', 'camera', 'license', 'view', 'down', 'featured', 'tag'])
    for r in result:
        ws.append(r)

    wb.save(f'{file_root + file_name}')
    wb.close()

def _custom_sleep(min=1, max=2.5):
    time.sleep(random.uniform(min, max))

def clean_text(text):
    return re.sub(r'[\\\/\?\*\[\]]+', '', text)

def _driver_init():
    options = webdriver.ChromeOptions()
    # 기타 옵션
    options.add_argument("disable-gpu")
    options.add_experimental_option('useAutomationExtension', False)
    options.add_experimental_option("excludeSwitches", ["enable-logging"])

    driver = webdriver.Chrome(options=options)
    driver.implicitly_wait(8)
    driver.maximize_window()
    _custom_sleep()
    return driver

def get_urls():
    wb = openpyxl.load_workbook('input.xlsx')
    ws = wb.active
    urls = []

    for row in ws.iter_rows(min_row=2, max_row=ws.max_row, min_col=1, max_col=1, values_only=True):
        if row[0] is not None:
            urls.append(row[0])
    wb.close()
    return urls

def safe_extract(soup, selector, index=0, attribute=None):
    try:
        element = soup.select(selector)[index]
        return element.text if attribute is None else element[attribute]
    except (IndexError, AttributeError, KeyError):
        return None

def main():
    driver = _driver_init()
    urls = get_urls()
    header = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/125.0.0.0 Safari/537.36',
        "Accept-Language": 'ko-KR,ko;q=0.9,en-US;q=0.8,en;q=0.7,ja;q=0.6,uz;q=0.5,zh-CN;q=0.4,zh;q=0.3',

    }
    rtn = []
    for url in urls:
        driver.get(url)
        _custom_sleep(3,5)
        html = driver.page_source
        soup = BeautifulSoup(html, 'html.parser')
        article = safe_extract(soup, 'div.R4HwX.B8k5U')

        temp = soup.find_all('a', class_='QpqSq')
        location = None
        for i in temp:
            if 'A map marker' in i.text:
                location = i.text.replace('A map marker', '')
                break

        description = safe_extract(soup, 'div.hhXC4')
        interest = ', '.join([i.text for i in soup.select('div.QeVg7 a')]) if soup.select('div.QeVg7 a') else None
        photos = soup.find('a', class_='oaSYM ZR5jm SNFLF').find('span', class_='Yp7ya').text
        likes = soup.find_all('a', class_='oaSYM ZR5jm')[0].find('span', class_='Yp7ya').text
        collections = soup.find_all('a', class_='oaSYM ZR5jm')[1].find('span', class_='Yp7ya').text

        # 작업
        driver.find_element(By.CLASS_NAME, 'fWieE').click()
        _custom_sleep(2, 4)
        test_count = 0
        while True:
            test_count += 1
            soup2 = BeautifulSoup(driver.page_source, 'html.parser')
            # 사진 설명
            camera = None
            photo_location = None
            published = None
            license = None

            _description = soup2.find_all('span', class_='FCwRH')
            for i in _description:
                if 'Camera' in i.find('desc').text:
                    camera = i.find('span', class_='jU5nt GcCli').text
                elif 'A map marker' in i.find('desc').text:
                    photo_location = i.find('span', class_='jU5nt GcCli wP5Cw FEdrY').text
                elif 'Calendar outlined' in i.find('desc').text:
                    published = i.find('span', class_='jU5nt GcCli').text
                elif 'Safety' in i.find('desc').text:
                    license = i.find('span', class_='jU5nt GcCli').text
            featured = safe_extract(soup2, 'span.DDZhq.ZR5jm', 2)
            tag = ', '.join([i.text for i in soup2.select('div.rx3zu._UNLg a.VyS40.GcCli.p4rnw')]) if soup2.select('div.rx3zu._UNLg a.VyS40.GcCli.p4rnw') else None

            current_url = driver.current_url.split('/')[-1]
            view_down = requests.get(f"https://unsplash.com/napi/photos/{current_url}/statistics", headers=header).json()
            # view = str(view_down.get('views').get('historical').get('values'))
            # down = str(view_down.get('downloads').get('historical').get('values'))
            date = view_down.get('views').get('historical').get('values')[0]['date']
            
            # 임시 리스트에 데이터 저장
            for _viwe, _down in zip(view_down.get('views').get('historical').get('values'), view_down.get('downloads').get('historical').get('values')):
                rtn.append([article, location, description, interest, photos, likes, collections, test_count, published, _viwe['date'], photo_location, camera, license, _viwe['value'], _down['value'], featured, tag])
 
            btns = driver.find_elements(By.CLASS_NAME, 'J8Hxc.thjlm')
            next_btn_found = False
            for btn in btns:
                if btn.find_element(By.TAG_NAME, 'path').get_attribute('d') == "M8.5 5.5 10 4l8 8-8 8-1.5-1.5L15 12 8.5 5.5Z":
                    btn.click()
                    _custom_sleep(1, 3)
                    next_btn_found = True
                    break
            if not next_btn_found:
                break

    _save_excel(rtn)        
    driver.quit()

if __name__ == "__main__":
    main()

# 실행파일 만들기
# pyinstaller --onefile main.py