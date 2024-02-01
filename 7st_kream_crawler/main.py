import time
import random
import json

from datetime import datetime, timedelta

from selenium import webdriver
from selenium.webdriver.common.by import By

def _driver_init():
    options = webdriver.ChromeOptions()
    options.add_experimental_option("excludeSwitches", ["enable-logging"])
    # options.add_argument("headless")

    driver = webdriver.Chrome(options=options)
    driver.implicitly_wait(5)
    driver.maximize_window()
    return driver

# 커스텀 함수
def _custom_sleep(min=2, max=4):
    time.sleep(random.uniform(min, max))

def _driver_login(driver: webdriver.Chrome):
    driver.get('https://kream.co.kr/login')
    driver.find_element(By.XPATH, '//*[@id="wrap"]/div[4]/div/div/div[1]/div/input').send_keys(_get_secrets('ID'))
    _custom_sleep()
    driver.find_element(By.XPATH, '//*[@id="wrap"]/div[4]/div/div/div[2]/div/input').send_keys(_get_secrets('PW'))
    _custom_sleep()
    driver.find_element(By.CLASS_NAME, 'btn.full.solid').click()
    _custom_sleep()
    return driver

def _get_secrets(name):
    with open('user.json', 'r', encoding='utf-8') as f:
        token = json.load(f)[name]
    return token

def main(driver: webdriver.Chrome):
    result = []
    seven_days_ago = datetime.now() - timedelta(days=7)
    i = 0
    while True:
        number = i + 1

        temp = driver.find_element(By.XPATH, f'//*[@id="__layout"]/div/div[3]/div[3]/div/div[3]/div/div[1]/div[{number}]')
        # 빠른배송
        try :
            quick_delivery = temp.find_element(By.CLASS_NAME, 'tag_text').text
        except:
            quick_delivery = 'N'
        # 브랜드
        brand = temp.find_element(By.CLASS_NAME, 'product_info_brand.brand').text
        # 상품URL
        product_url = temp.find_element(By.CLASS_NAME, 'item_inner').get_attribute('href')
        # 상품명
        title = temp.find_element(By.CLASS_NAME, 'name').text
        # 관심상품
        wish = temp.find_element(By.CLASS_NAME, "wish_figure").text
        # 스타일
        style = temp.find_element(By.CLASS_NAME, "review_figure").text


        # 포커스 이동
        driver.execute_script(f"window.open('{product_url}');")
        _custom_sleep(5,8)
        driver.switch_to.window(driver.window_handles[1])


        # 모델번호(in)
        model_number = driver.find_element(By.XPATH, '//*[@id="wrap"]/div[4]/div[1]/div[1]/div[2]/div/div[1]/div[4]/div/dl/div[3]/div[2]').text
        # 최근거래가
        recent_deal_price = driver.find_element(By.XPATH, '//*[@id="wrap"]/div[4]/div[1]/div[1]/div[2]/div/div[1]/div[4]/div/dl/div[1]/div[2]/div[1]/span[1]').text
        # 즉시구매가
        buy_now_price = driver.find_element(By.XPATH, '//*[@id="wrap"]/div[4]/div[1]/div[1]/div[2]/div/div[1]/div[5]/div/button[1]/div/span[1]/em').text
        # 즉시 판매가
        sell_now_price = driver.find_element(By.XPATH, '//*[@id="wrap"]/div[4]/div[1]/div[1]/div[2]/div/div[1]/div[5]/div/button[2]/div/span[1]/em').text


        # 클릭
        driver.find_element(By.CLASS_NAME, 'btn.outlinegrey.full.medium').click()
        _custom_sleep()
        # 데이터 가져오기
        body = driver.find_element(By.XPATH, '//*[@id="panel1"]/div/div/div[2]')

        j = 1
        sales_volume_7_days = 0
        transaction_volume_7_days = 0
        while True:
            days = body.find_element(By.XPATH, f'./div[{j}]/div[3]/span').text
            sales = body.find_element(By.XPATH, f'./div[{j}]/div[2]/span').text
            sales = sales.replace('원','').replace(',', '')  # 콤마 제거 추가
            j += 1
            
            date = datetime.strptime(days, "%y/%m/%d")
            sales_volume_7_days += int(sales)
            if date < seven_days_ago:
                break
            sales_volume_7_days += int(sales)
            transaction_volume_7_days += 1

            if j % 50 == 0:
                driver.execute_script('arguments[0].scrollTop = arguments[0].scrollHeight', body)  # 그 요소를 스크롤
                time.sleep(1)  # wait for the page to load
        # 포커스 이동
        _custom_sleep()
        driver.close()
        result.append([quick_delivery, brand, title, wish, style, model_number, recent_deal_price, buy_now_price, sell_now_price, sales_volume_7_days, transaction_volume_7_days])
        print(result)
        _custom_sleep()
        driver.switch_to.window(driver.window_handles[0])
        i += 1

if __name__ == '__main__':
    # keyword = input('검색어를 입력하세요: ')
    keyword = '구찌'
    driver = _driver_init()
    driver = _driver_login(driver)
    driver.get(f'https://kream.co.kr/search?keyword={keyword}')
    _custom_sleep(5,8)
    # 옵션 선택 추가
    # 정렬 추가 <- 어짜피 다할꺼면 정렬이 필요함?
    main(driver)
    _custom_sleep()
    driver.quit()
    
# 실행파일 테스트
# pyinstaller --onefile --noconsole --debug=all selenium_base.py