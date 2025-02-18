import time
import random
import os
import requests
import openpyxl
from bs4 import BeautifulSoup
from selenium import webdriver
from selenium.webdriver.common.by import By


def _custom_sleep(min=1, max=2.5):
    time.sleep(random.uniform(min, max))


def naver_map_picture(keywords, codes):
    results = []
    for keyword, code in zip(keywords, codes):
        driver = _init_driver()
        driver.get(f'https://map.naver.com/p/search/{keyword}')
        _custom_sleep(4, 5)
        try:
            driver.switch_to.frame(driver.find_element(By.ID, 'entryIframe'))
            _custom_sleep(2, 3)
            soup = BeautifulSoup(driver.page_source, 'html.parser')
            address = soup.find('span', class_='LDgIH')
            if address:
                address = address.text
            else:
                address = 'not find address'

            connect = soup.find('span', class_='xlx7Q')
            if connect:
                connect = connect.text
            else:
                connect = 'not find connect'

            driver.get(driver.current_url + '&placePath=/photo')
            _custom_sleep(3, 4)
            driver.switch_to.frame(driver.find_element(By.ID, 'entryIframe'))
            _custom_sleep(2, 3)

            img_list = []
            temp_list_len = 0
            while True:
                break_flag = False
                driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
                img_area = driver.find_element(By.CLASS_NAME, 'place_section_content')
                _custom_sleep(4, 7)
                a = img_area.find_elements(By.TAG_NAME, 'img')

                for i in a:
                    if i.get_attribute('src') not in img_list:
                        img_list.append(i.get_attribute('src'))
                        
                if len(img_list) == temp_list_len:
                    break_flag = True
                temp_list_len = len(img_list)

                if break_flag:
                    break

            # 이미지 저장
            os.makedirs(code, exist_ok=True)
            for idx, img_url in enumerate(img_list, start=1):
                img_data = requests.get(img_url).content
                _custom_sleep(1, 3)
                with open(os.path.join(code, f'{idx}.jpg'), 'wb') as handler:
                    handler.write(img_data)

            result = {
                'address': address,
                'connect': connect,
                'code': code,
                'img_list': img_list
            }
            results.append(result)
            driver.close()
            _custom_sleep(2, 4)
            driver.quit()
            _custom_sleep(2, 4)
        except Exception as e:
            result = {'error': str(e), 'code': code}
            results.append(result)
            driver.close()
            _custom_sleep(2, 4)
            driver.quit()
            _custom_sleep(2, 4)


    # 파일 저장
    workbook = openpyxl.Workbook()
    sheet = workbook.active
    sheet.title = "Results"
    sheet.append(['Address', 'Connect', 'Code', 'Img File Names'])

    for result in results:
        img_file_names = result.get('img_list', [])
        for idx, img_file in enumerate(result.get('img_list', []), start=1):
            sheet.append([
                result.get('address', 'N/A'),
                result.get('connect', 'N/A'),
                result.get('code', 'N/A'),
                f'{idx}.jpg'
            ])

    workbook.save('results.xlsx')
    
    return results


def openxl_code():
    import openpyxl
    workbook = openpyxl.load_workbook('sample.xlsx')
    sheet = workbook.active

    # 1열과 2열 읽기
    keys = []
    codes = []

    for row in sheet.iter_rows(min_row=1, max_row=sheet.max_row, min_col=1, max_col=2):
        key = row[0].value
        code = row[1].value
        if key is not None and code is not None:
            keys.append(key)
            codes.append(code)
    workbook.close()

    return keys, codes

def _init_driver():
    options = webdriver.ChromeOptions()
    # 에러제거 옵션
    options.add_argument('--ignore-certificate-errors')
    options.add_argument('--ignore-ssl-errors')
    options.add_argument('--no-sandbox')
    options.add_argument('--disable-dev-shm-usage')
    # options.add_argument('headless')
    
    driver = webdriver.Chrome(options=options)
    _custom_sleep(1, 2)
    return driver

if __name__ == "__main__":
    try :
        keys, code = openxl_code()    
        # options.add_argument('headless')
        results = naver_map_picture(keys, code)
    except Exception as e:
        with open('error.txt', 'w') as handler:
            handler.write(str(e))

#pyinstaller --onefile logic.py
