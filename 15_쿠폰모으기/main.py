import os
import openpyxl

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.common.exceptions import NoSuchElementException
from bs4 import BeautifulSoup

from login import lotte_log, gmarket_log
from util import _custom_sleep, _get_secrets
from save import _save_excel

def _driver_init():
    user_data = _get_secrets('Chrome')
    options = webdriver.ChromeOptions()
    options.add_argument("disable-gpu")
    options.add_argument(f"--user-data-dir={user_data}")
    options.add_experimental_option('excludeSwitches', ['enable-automation'])
    options.add_experimental_option("detach", True)

    driver = webdriver.Chrome(options=options)
    driver.implicitly_wait(8)
    driver.maximize_window()
    return driver

def lotte(driver: webdriver.Chrome, lotte_urls):
    lotte_log(driver)
    
    lotte_rtn = []
    for url in lotte_urls:
        if url is None:
            lotte_rtn.append([None, None])
            continue
        if 'lotteon' not in url:
            lotte_rtn.append([None, None])
            continue
        driver.get(url)
        _custom_sleep(5,6)

        soup = BeautifulSoup(driver.page_source, 'html.parser')
        title_error = soup.find_all(class_='titleError')     
        if title_error:
            lotte_rtn.append(['품절', '품절'])
            continue   
        try :
            L_normal_price = driver.find_element(By.CLASS_NAME, 'pd-price__info--number.originPrice').text
            L_normal_price = L_normal_price.split('\n')[1]
            L_normal_price = L_normal_price.replace(',', '')
        except NoSuchElementException:
            L_normal_price = driver.find_element(By.CLASS_NAME, 'pd-price__info--number').text
            L_normal_price = L_normal_price.split('\n')[1]
            L_normal_price = L_normal_price.replace(',', '').replace('원', '')
        driver.find_element(By.XPATH, '//*[@id="stickyTopParent"]/div[2]/section[3]/div/button').click()
        _custom_sleep(3,4)
        text = driver.find_element(By.XPATH, '//*[@id="promSuggestTxt"]').text
        if "완료" in text:
            pass
        else:
             driver.find_element(By.XPATH, '//*[@id="modals-container"]/div/div/div[2]/div/h2/div/div[2]/div').click()
        driver.find_element(By.XPATH, '//*[@id="modals-container"]/div/div/div[2]/div/div[3]/div/button').click()
        _custom_sleep(2,3)

        # 할인가
        try :
            L_sale_price = driver.find_element(By.XPATH, '//*[@id="stickyTopParent"]/div[2]/section[4]/div/dl[2]/dt/span').text
            L_sale_price = L_sale_price.replace('원', '').replace(',', '')
            L_sale_price = int(L_sale_price)
        except NoSuchElementException:
            L_sale_price = None
        lotte_rtn.append([int(L_normal_price), L_sale_price])
    
    _custom_sleep(5, 10)
    return lotte_rtn

def wemakeprice(driver: webdriver.Chrome, wemakeprice_urls):
    wemakeprice_rtn = []
    for url in wemakeprice_urls:
        if url is None:
            wemakeprice_rtn.append([None, None])
            continue
        if 'wemakeprice' not in url:
            wemakeprice_rtn.append([None, None])
            continue


        driver.get(url)
        _custom_sleep(5,6)
        #뜨는 알람 확인
        try:
            temp = driver.switch_to.alert
            temp.accept()
            wemakeprice_rtn.append(["품절", "품절"])
            continue
        except:
            pass

        W_normal_price = driver.find_element(By.CLASS_NAME, 'sale_price').text
        W_normal_price = W_normal_price.replace('원', '').replace(',', '')

        try:
            W_sale_price = driver.find_element(By.CLASS_NAME, 'cp_price').text
            W_sale_price = W_sale_price.replace('원', '').replace(',', '')
            W_sale_price = int(W_sale_price)
        except NoSuchElementException:
            W_sale_price = None

        wemakeprice_rtn.append([int(W_normal_price), W_sale_price])
    _custom_sleep(5, 10)
    return wemakeprice_rtn

def gmarket(driver: webdriver.Chrome, gmarket_urls):
    gmarket_log(driver)
    gmarket_rtn = []
    for url in gmarket_urls:
        if url is None:
            gmarket_rtn.append([None, None])
            continue
        if 'gmarket' not in url:
            gmarket_rtn.append([None, None])
            continue
        driver.get(url)
        _custom_sleep(5,6)

        #판매종료 확인
        soup = BeautifulSoup(driver.page_source, 'html.parser')
        title_error = soup.find_all(attrs={'class': 'price_real text__soldout'})

        if title_error:
            gmarket_rtn.append(["품절", "품절"])
            continue    
        

        is_origin = driver.find_elements(By.XPATH, '//*[@id="itemcase_basic"]/div[1]/div')

        is_original = driver.find_element(By.XPATH, f'//*[@id="itemcase_basic"]/div[1]/div[{len(is_origin)}]/span[2]')
        soup = BeautifulSoup(is_original.get_attribute('innerHTML'), 'html.parser')
        temp = soup.select_one('.price_original')

        if temp:
            G_normal_price = driver.find_element(By.CLASS_NAME, 'price_original').text
            G_normal_price = G_normal_price.replace('원', '').replace(',', '')
        else :
            G_normal_price = driver.find_element(By.XPATH, f'//*[@id="itemcase_basic"]/div[1]/div[{len(is_origin)}]/span[2]/strong').text
            G_normal_price = G_normal_price.replace('원', '').replace(',', '')

        #TODO: 쿠폰 변경로직
        
        try:
            G_sale_price = driver.find_element(By.XPATH, f'//*[@id="itemcase_basic"]/div[1]/div[{len(is_origin)}]/span[3]/strong').text
            G_sale_price = G_sale_price.replace('원', '').replace(',', '')
            G_sale_price = int(G_sale_price)
        except NoSuchElementException:
            G_sale_price = None
        gmarket_rtn.append([int(G_normal_price), G_sale_price])
    _custom_sleep(5, 10)
    return gmarket_rtn


def main():
    driver = _driver_init()
    # 1. 엑셀 가져오기
    wb = openpyxl.load_workbook('result.xlsx')
    ws = wb.active

    lotte_rtn = []
    wemakeprice_rtn = []
    gmarket_rtn = []
    try:
        lotte_urls = []
        for i in range(2, ws.max_row+1):
            lotte_urls.append(ws.cell(i, 3).value)
        lotte_rtn = lotte(driver, lotte_urls)

        # driver.close()
        # driver.quit()
        # _custom_sleep(10, 15)
        # driver = _driver_init()

        wemakeprice_urls = []
        for i in range(2, ws.max_row+1):
            wemakeprice_urls.append(ws.cell(i, 6).value)
        wemakeprice_rtn = wemakeprice(driver, wemakeprice_urls)

        # driver.close()
        # driver.quit()
        # _custom_sleep(10, 15)
        # driver = _driver_init()

        gmarket_urls = []
        for i in range(2, ws.max_row+1):
            gmarket_urls.append(ws.cell(i, 9).value)
        gmarket_rtn = gmarket(driver, gmarket_urls)
    except Exception as e:
        wb.close()
        # 3. 엑셀에 저장하기
        _save_excel(lotte_rtn, wemakeprice_rtn, gmarket_rtn)
        driver.close()
        driver.quit()
        raise e
    wb.close()
    # 3. 엑셀에 저장하기
    _save_excel(lotte_rtn, wemakeprice_rtn, gmarket_rtn)
    driver.close()
    driver.quit()

if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        os.system(f'msg * "작업중 {e}가 발생했습니다. 엑셀을 확인 하시고 다시 실행해 주세요."')
    else:
        os.system('msg * "작업이 완료되었습니다."')


# 실행파일 만들기
# pyinstaller --onefile --noconsole main.py

# 실행파일 테스트
# pyinstaller --onefile --noconsole --debug=all main.py
    
## 드라이버 포함일떄
# pyinstaller --onefile --noconsole --add-binary "chromedriver.exe;." main.py