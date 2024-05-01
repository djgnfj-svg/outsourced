#셀레니움  기본시작
'''
python -m venv venv
venv\Scripts\activate
pip install openpyxl selenium requests beautifulsoup4 pyinstaller
'''
# 셀레니움 기본 드리이버 초기화
import os
import time
import json
import random
import openpyxl

from selenium import webdriver
from selenium.webdriver.common.by import By

from bs4 import BeautifulSoup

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
    _custom_sleep()
    return driver

# 커스텀 함수
def _custom_sleep(min=1, max=2.5):
    time.sleep(random.uniform(min, max))

def _get_secrets(name, file_name='user.json'):
    with open(file_name, 'r', encoding='utf-8') as f:
        token = json.load(f)[name]
    return token

# 엑셀저장
def _save_excel(result, file_name=f'result_{time.strftime("%Y%m%d_%H%M")}.xlsx', tap_name=None):
    file_root = './'
    try:
        wb = openpyxl.load_workbook(file_root + file_name)
    except FileNotFoundError:
        wb = openpyxl.Workbook()

    if tap_name not in wb.sheetnames:
        ws = wb.create_sheet(tap_name)
    else:
        ws = wb[tap_name]
    ws.append(['이름', '리뷰', '별점', '날짜'])
    
    for r in result:
        ws.append(r)

    # _style_excel(ws)
    if 'Sheet' in wb.sheetnames:
        wb.remove(wb['Sheet'])
    wb.save(file_root + file_name)
    wb.save(f'{file_root + file_name}')

def _main_logic(driver: webdriver.Chrome):
    rtn = []
    driver.find_element(By.CLASS_NAME, 'Ggdpnf.kno-fb-ctx').find_element(By.TAG_NAME, 'a').click()
    _custom_sleep()

    count = driver.find_element(By.CLASS_NAME, 'F7nice').find_elements(By.TAG_NAME, 'span')[-1].text
    count = int(count.replace('개', '').replace('(', '').replace(')', '').replace(',', ''))
    _custom_sleep()
    driver.find_elements(By.CLASS_NAME, 'hh2c6')[1].click()
    _custom_sleep()
    buttons = driver.find_elements(By.CLASS_NAME, 'g88MCb.S9kvJb')
    for b in buttons:
        if '정렬' in b.text:
            b.click()
            break

    _custom_sleep()
    options = driver.find_elements(By.CLASS_NAME, 'fxNQSd')
    for o in options:
        if '최신순' in o.text:
            o.click()
            break
    _custom_sleep(1,2)


    for _ in range(int(count/10)):
        try:
            scroll = driver.find_element(By.CLASS_NAME, 'lXJj5c.Hk4XGb')
        except:
            scroll = driver.find_elements(By.CLASS_NAME, 'jftiEf.fontBodyMedium')[-1]
        driver.execute_script("arguments[0].scrollIntoView();", scroll)
        _custom_sleep()
    
    all_detail = driver.find_elements(By.CLASS_NAME, 'w8nwRe.kyuRq')
    for detail in all_detail:
        detail.click()
        _custom_sleep(0.5,1)
   
    soup = BeautifulSoup(driver.page_source, 'html.parser')
    reviews = soup.find_all('div', class_='jftiEf fontBodyMedium')
    for r in reviews:
        name = r.find('div', class_='d4r55').text
        review = r.find('div', class_='MyEned')
        if review:
            review = review.text
        else:
            review = ''
        star = r.find_all('span', class_='hCCjke vzX5Ic google-symbols NhBTye')
        if star:
            star = len(star)
        else:
            star = 0
        date = r.find('span', class_='rsqaWe').text
        rtn.append([name, review, star, date])
    return rtn

def main():
    keyword = input('검색어를 입력하세요: ')
    # keyword = '삼례문화예술촌' # 된다.
    # keyword = '전주팔복예술공장' #된다.
    # keyword = '완주 삼례 문화예술 촌' # 안된다.
    driver = _driver_init()
    try:
        driver.get(f'https://www.google.com/search?q={keyword}')
    except:
        try:
            driver.get(f'https://www.google.com/search?q={keyword}')
        except:
            os.system('msg * "맵정보를 찾을 수 없습니다."')
            driver.quit()
            return
    _custom_sleep()
    rtn = _main_logic(driver)    
    _save_excel(rtn)
    driver.quit()

if __name__ == "__main__":
    main()


# 실행파일 만들기
# pyinstaller --onefile main.py