import re
import os
import json
import time
import random
from bs4 import BeautifulSoup
import openpyxl

import requests
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.common.exceptions import NoSuchElementException

def _style_excel(ws):
    for row in ws.iter_rows(min_row=1, max_row=ws.max_row):
        for cell in row:
            cell.border = openpyxl.styles.Border(left=openpyxl.styles.Side(style='thin'), right=openpyxl.styles.Side(style='thin'), top=openpyxl.styles.Side(style='thin'), bottom=openpyxl.styles.Side(style='thin'))
    ws.auto_filter.ref = ws.dimensions
    ws.auto_filter.add_filter_column(0, ["1", "2", "3", "4", "5", "6", "7", "8", "9", "10"])
    ws.auto_filter.add_sort_condition("A2:A1000")

def _save_excel(result, file_root='./', file_name='result', tap_name='결과', date=True):
    if date:
        file_name = time.strftime("%Y%m%d_%H%M") + "_" + file_name
    if ".xlsx" not in file_name:
        file_name += '.xlsx'

    is_load = False
    try:
        wb = openpyxl.load_workbook(file_root + file_name)
        is_load = True
    except FileNotFoundError:
        wb = openpyxl.Workbook()

    # if tap_name not in wb.sheetnames:
    #     ws = wb.create_sheet(tap_name)
    #     if 'Sheet' in wb.sheetnames:
    #         wb.remove(wb['Sheet'])
    # else:
    #     ws = wb[tap_name]
    ws = wb.active
    if not is_load:
        ws.append(['브랜드', '상품명', '대표썸네일', '상세페이지 이미지 전체', '판매가', '사이즈', '색상'])
    for r in result:
        r = ['\n'.join(item) if isinstance(item, list) else item for item in r]
        ws.append(r)

    # _style_excel(ws)
    wb.save(f'{file_root + file_name}')
    wb.close()

def _custom_sleep(min=2, max=5):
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
    options = webdriver.ChromeOptions()
    options.add_argument("disable-gpu")
    options.add_experimental_option('useAutomationExtension', False)
    options.add_experimental_option("excludeSwitches", ["enable-logging"])

    driver = webdriver.Chrome(options=options)
    driver.implicitly_wait(4)
    driver.maximize_window()
    _custom_sleep()
    return driver

def login(driver):
    driver.find_element(By.XPATH, '/html/body/div[1]/div/div/div[1]/table/tbody/tr/td[1]/a').click()
    _custom_sleep()
    driver.find_element(By.NAME, 'am_id').send_keys(_get_secrets('id'))
    _custom_sleep()
    driver.find_element(By.NAME, 'am_pwd').send_keys(_get_secrets('pwd'))
    _custom_sleep()
    driver.find_element(By.XPATH, '/html/body/table/tbody/tr/td/div[2]/div[1]/div[2]/a').click()
    _custom_sleep(3, 4)

def search(driver, keyword):
    driver.find_element(By.NAME, 'all_search').send_keys(keyword)
    _custom_sleep()
    driver.find_element(By.NAME, 'all_search').send_keys(u'\ue007')
    _custom_sleep(4, 5)

def _save_images(image_urls, folder_path, is_thumbnail=False, detail_folder_name='None'):
    if not os.path.exists(folder_path):
        os.makedirs(folder_path)

    if is_thumbnail:
        image_data = requests.get(image_urls[0]).content
        _custom_sleep()
        with open(os.path.join(folder_path, '썸네일.jpg'), 'wb') as handler:
            handler.write(image_data)
    else:
        for idx, url in enumerate(image_urls):
            _custom_sleep()
            image_data = requests.get(url).content
            with open(os.path.join(folder_path, f'{detail_folder_name}_{idx + 1}.jpg'), 'wb') as handler:
                handler.write(image_data)

def main(keyword):
    driver = _driver_init()
    driver.get('http://www.i-rang.com/')
    _custom_sleep()
    driver.switch_to.frame(driver.find_element(By.NAME, 'main'))
    login(driver)
    search(driver, keyword)
    
    sold_out = driver.find_elements(By.XPATH, '/html/body/form/div/div/div/div[1]/center/font')
    if sold_out:
        message_box("알림", "검색결과가 없습니다.")
        driver.quit()
        return

    folder_name = time.strftime("%Y%m%d_%H%M") + "_" + keyword
    count = 0
    while True:
        posts = []
        soup = BeautifulSoup(driver.page_source, 'html.parser')
        a_tag = soup.find_all('a', href=True)
        for a in a_tag:
            if a['href'] is None:
                continue
            if 'list.php?' in a['href']:
                posts.append(a['href'])
        for post in posts:
            rtn = []
            try:
                driver.execute_script(f'window.open("http://www.i-rang.com/{post}");')
                driver.switch_to.window(driver.window_handles[1])
                _custom_sleep(3, 4)

                soup2 = BeautifulSoup(driver.page_source, 'html.parser')
                sold_out = soup2.find_all('font')
                is_sold_out = False
                for s in sold_out:
                    if '품절' in s.text:
                        driver.close()
                        driver.switch_to.window(driver.window_handles[0])
                        is_sold_out = True
                        break

                if is_sold_out:
                    continue

                _main_table = driver.find_elements(By.XPATH, '/html/body/form/div/div/div/div[1]/div[1]/div[2]/table/tbody/tr/td[3]/div[1]/table/tbody/tr')
                name = driver.find_element(By.CLASS_NAME, 'text13').text
                for tr in _main_table:
                    if '브랜드' in tr.text:
                        _brand = tr.find_elements(By.TAG_NAME, 'td')[-1].text
                        match = re.search(r'^[^(]+|(?<=\))[^(]+', _brand)
                        if match:
                            brand = match.group(0).strip()
                    elif '공급가' in tr.text:
                        price = tr.find_elements(By.TAG_NAME, 'td')[-1].text.split('원')[0].replace(',', '')

                thumb = driver.find_element(By.ID, 'pic1').find_element(By.TAG_NAME, 'img').get_attribute('src')
                detail_temp = driver.find_element(By.XPATH, '/html/body/form/div/div/div/div[1]/div[5]').find_elements(By.TAG_NAME, 'img')
                detail = [d.get_attribute('src') for d in detail_temp]

                _sub_table = driver.find_elements(By.XPATH, '/html/body/form/div/div/div/div[1]/div[1]/div[2]/table/tbody/tr/td[3]/table/tbody/tr[2]/td/table/tbody/tr')
                for tr in _sub_table:
                    if '치수' in tr.text:
                        try:
                            size = tr.find_elements(By.TAG_NAME, 'td')[1].text
                        except NoSuchElementException:
                            size = driver.find_element(By.NAME, 'jab_size').find_element(By.TAG_NAME, 'option').get_attribute('value')
                    if '색상' in tr.text:
                        color = driver.find_element(By.NAME, 'color').find_element(By.TAG_NAME, 'option').get_attribute('value')

                size = size.replace(' ', '')
                rtn.append([brand, name, thumb, detail, price, size, color])

                count += 1
                product_folder_path = os.path.join(folder_name, name + clean_text(str(count)+"번 상품"))
                detail_folder_path = os.path.join(product_folder_path, '상세페이지 이미지 전체')

                _save_images([thumb], product_folder_path, is_thumbnail=True)
                _save_images(detail, detail_folder_path, detail_folder_name=name)

                driver.close()
                driver.switch_to.window(driver.window_handles[0])
                _custom_sleep(3, 5)
                _save_excel(rtn, file_name=keyword, date=False, file_root=folder_name)
            except Exception as e:
                driver.close()
                driver.switch_to.window(driver.window_handles[0])
                _custom_sleep(3, 5)

        driver.switch_to.default_content()
        driver.switch_to.frame(driver.find_element(By.NAME, 'main'))
        a_tag = driver.find_elements(By.TAG_NAME, 'a')
        for a in a_tag:
            if "다음" in a.text:
                a.click()
                _custom_sleep(3, 4)
                break
        else:
            break

    driver.quit()

if __name__ == "__main__":
    key_word = input("검색어를 입력하세요: ")
    main(key_word)


# pyinstaller --onefile main.py