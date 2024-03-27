import openpyxl
import time
import random

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.common.exceptions import NoSuchElementException

def _custom_sleep(min=2, max=4):
    time.sleep(random.uniform(min, max))


def _driver_init():
    options = webdriver.ChromeOptions()
    options.add_experimental_option("excludeSwitches", ["enable-logging"])
    # options.add_argument("headless")

    driver = webdriver.Chrome(options=options)
    driver.implicitly_wait(10)
    driver.maximize_window()
    return driver


def _style_excel(ws):
    for row in ws.iter_rows(min_row=2, max_row=ws.max_row, min_col=5, max_col=5):
        for cell in row:
            cell.hyperlink = cell.value
            cell.style = "Hyperlink"
    ws.auto_filter.ref = ws.dimensions
    ws.auto_filter.add_filter_column(0, ["1", "2", "3", "4", "5"])
    ws.auto_filter.add_sort_condition("A2:A1000")

def _save_excel(result, interests):
    #파일이 없다면 생성

    wb = openpyxl.Workbook()
    ws = wb.active
    ws.append(['기업명', '분류', '기업 정보', '부스 위치', 'URL'])
    for r in result:
        ws.append(r)
    _style_excel(ws)
    wb.save(f'reseult{interests}.xlsx')



from temp import links
if __name__ == "__main__":
    file_count = 32
    for link in links[file_count:]:
        driver = _driver_init()
        result = []
        driver.get(link)
        # 쿠키허용
        try:
            driver.find_element(By.ID, 'onetrust-accept-btn-handler').click()
        except NoSuchElementException:
            pass
        _custom_sleep(4, 5)
        while True:
            products = driver.find_elements(By.XPATH, '//*[@id="traversable-list-937432"]/tbody/tr')
            # 분류
            interests=link.split('=')[-1]
            for product in products:
                location = ''
                product_link = product.get_attribute('data-href')
                driver.execute_script(f"window.open('https://www.mwcbarcelona.com/{product_link}');")
                _custom_sleep(3, 4)
                driver.switch_to.window(driver.window_handles[1])

                try:
                    title = driver.find_element(By.XPATH, '//*[@id="exhibitor-header"]/div/div[1]/div[1]/h1').text
                except NoSuchElementException:
                    title = driver.find_element(By.XPATH, '//*[@id="exhibitor-header"]/div/div[1]/div/h1').text
                info = driver.find_element(By.CLASS_NAME, 'wysiwyg').text
                # link 에 따른 예외처리
                
                options = driver.find_elements(By.XPATH, '//*[@id="exhibitor-container"]/aside/div/h5')
                for i, option in enumerate(options):
                    if option.text in "LOCATION":
                        locationis = driver.find_elements(By.XPATH, '//*[@id="exhibitor-container"]/aside/div/h5/following-sibling::ul/p')
                        for l in locationis:
                            location += l.text + '\n'

                url = driver.current_url
                result.append([title, interests, info, location, url])
                print(result[-1])
                driver.close()
                driver.switch_to.window(driver.window_handles[0])
            try:
                a = driver.find_element(By.CLASS_NAME, 'ais-Pagination-item--nextPage').find_element(By.TAG_NAME, 'a')
                driver.execute_script("arguments[0].scrollIntoView();", a)  
                _custom_sleep(3, 4)
                driver.find_element(By.CLASS_NAME, 'ais-Pagination-item--nextPage').find_element(By.TAG_NAME, 'a').click()
                _custom_sleep(3, 4)
            except NoSuchElementException:
                break

        _save_excel(result, str(file_count))
        file_count += 1
        driver.close()
        driver.quit()
        time.sleep(10)