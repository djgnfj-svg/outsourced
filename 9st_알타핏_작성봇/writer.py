import time
import random
import json
import openpyxl
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

def _custom_sleep(min=1, max=3):
    time.sleep(random.uniform(min, max))

def _get_secrets(name):
    with open('user.json', 'r', encoding='utf-8') as f:
        token = json.load(f)[name]
    return token

def _driver_init():
    options = webdriver.ChromeOptions()
    options.add_experimental_option("excludeSwitches", ["enable-logging"])
    # options.add_argument("headless")

    driver = webdriver.Chrome(options=options)
    driver.implicitly_wait(5)
    driver.maximize_window()
    return driver

def _driver_login(driver : webdriver.Chrome):
    driver.get('https://altafit.co.kr/member/login.html')
    driver.find_element(By.ID, 'member_id').send_keys(_get_secrets('ID'))
    _custom_sleep(1,2)
    driver.find_element(By.ID, 'member_passwd').send_keys(_get_secrets('PW'))
    _custom_sleep(1.2)
    driver.find_element(By.CLASS_NAME, 'btnLogin').click()
    _custom_sleep()
    return driver

def main(driver: webdriver.Chrome, URL):
    driver.get(URL)
    try :
        review_link = WebDriverWait(driver, 5).until(EC.presence_of_element_located((By.XPATH, '//*[@id="prdReview"]/div/p[3]/span/a[1]'))).get_attribute('href')
    except:
        review_link = WebDriverWait(driver, 5).until(EC.presence_of_element_located((By.XPATH, '//*[@id="prdReview"]/div/p[2]/span/a[1]'))).get_attribute('href')
    driver.get(review_link)
    _custom_sleep()
    try:
        result = driver.switch_to.alert
        result.dismiss()
    except:
        pass
    
    wb = openpyxl.load_workbook('result.xlsx')
    sheet = wb.active
    for row in sheet.iter_rows(min_row=2):
        title = row[0].value
        content = row[1].value
        id = row[2].value
        star = row[3].value

        WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.ID, 'subject')))
        try:
            driver.find_element(By.ID, 'subject').send_keys(title)
        except:
            pass
        driver.find_element(By.ID, f'point{5-int(star)}').click()
        _custom_sleep(1,2)
        driver.switch_to.frame('content_IFRAME')
        try:
            driver.find_element(By.ID, 'content_BODY').send_keys(content)
        except:
            pass
        driver.switch_to.default_content()
        _custom_sleep(1,2)
        #driver.find_element(By.ID, 'writer').send_keys(id)

        driver.find_element(By.XPATH, '//*[@id="boardWriteForm"]/div/div[3]/span[2]/a[1]').click()
        _custom_sleep(1,2)
        WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.XPATH, '//*[@id="prdReview"]/div/p[2]/span/a[1]')))
        review_link = driver.find_element(By.XPATH, '//*[@id="prdReview"]/div/p[2]/span/a[1]').get_attribute('href')
        driver.get(review_link)


if __name__ == "__main__":
    URL = 'https://altafit.co.kr/product/detail.html?product_no=15'
    driver = _driver_init()
    #driver = _driver_login(driver)
    main(driver, URL)
    driver.quit()


# 실행파일 테스트
# pyinstaller --onefile --debug=all selenium_base.py