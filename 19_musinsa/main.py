import re
import os
import time
import random
import openpyxl
from selenium import webdriver
from selenium.webdriver.common.by import By
from bs4 import BeautifulSoup

def _driver_init():
    options = webdriver.ChromeOptions()
    options.add_experimental_option("excludeSwitches", ["enable-logging"])
    options.add_argument("disable-gpu")
    # options.add_argument("headless")

    driver = webdriver.Chrome(options=options)
    driver.implicitly_wait(10)
    driver.maximize_window()
    return driver

# 커스텀 함수
def _custom_sleep(min=2, max=3):
    time.sleep(random.uniform(min, max))


# 엑셀스타일
def _style_excel(ws):
    # for row in ws.iter_rows(min_row=2, max_row=ws.max_row, min_col=2, max_col=3):
    #     for cell in row:
    #         cell.hyperlink = cell.value
    #         cell.style = "Hyperlink"
    for row in ws.iter_rows(min_row=1, max_row=ws.max_row):
        for cell in row:
            cell.border = openpyxl.styles.Border(left=openpyxl.styles.Side(style='thin'), right=openpyxl.styles.Side(style='thin'), top=openpyxl.styles.Side(style='thin'), bottom=openpyxl.styles.Side(style='thin'))
    ws.auto_filter.ref = ws.dimensions
    ws.auto_filter.add_filter_column(0, ["1", "2", "3", "4", "5", "6", "7", "8", "9", "10"])
    ws.auto_filter.add_sort_condition("A2:A1000")

# 엑셀저장
def _save_excel(result, page):
    wb = openpyxl.Workbook()
    ws = wb.active
    ws.append(['브랜드', '상품명', '기본가', '최소가', '최대가', '성별', '썸네일', '옵션1', '옵션2', '상품URL', '상품이미지URL'])
    for r in result:
        ws.append(r)

    _style_excel(ws)
    wb.save(f'{page}_결과.xlsx')

def temp(text):
    text = text.replace('옵션 선택', '').replace('\n', ',')
    text = text.replace('(품절)', '')
    text = text.replace('(마지막 1개)', '')
    text = re.sub(r'\(\d+개 남음\)', '', text)  # (숫자개 남음) 패턴 제거
    text = text.replace('====> APP에서 재입고 알림 받기', '')
    
    return text

def main(page):
    driver = _driver_init()
    rtn = []
    while True:
        driver.get(f'https://www.musinsa.com/search/musinsa/goods?q=%ED%81%B4%EB%A6%AC%EC%96%B4%EB%9F%B0%EC%8A%A4&list_kind=small&sortCode=discount_rate&sub_sort=&page={page}&display_cnt=0&saleGoods=false&includeSoldOut=false&setupGoods=false&popular=false&category1DepthCode=&category2DepthCodes=&category3DepthCodes=&selectedFilters=&category1DepthName=&category2DepthName=&brandIds=&price=&colorCodes=&contentType=&styleTypes=&includeKeywords=&excludeKeywords=&originalYn=N&tags=&campaignId=&serviceType=&eventType=&type=&season=&measure=&openFilterLayout=N&selectedOrderMeasure=&shoeSizeOption=&groupSale=false&d_cat_cd=&attribute=&plusDeliveryYn=')
        _custom_sleep(3, 4)
        #bs4로 페이지 소스 가져오기
        html = driver.page_source
        soup = BeautifulSoup(html, 'html.parser')

        if soup.select('.search-nr-case'):
            break

        _custom_sleep()
        products = driver.find_elements(By.CLASS_NAME, 'li_box')

        for product in products:
            #최소가, 최대가
            min_cost, max_cost = 0, 0

            # 상품URL
            product_url = product.find_element(By.CLASS_NAME, 'img-block').get_attribute('href')
            
            # 새탭에서 열기
            driver.execute_script(f'window.open("{product_url}");')
            driver.switch_to.window(driver.window_handles[1])
            _custom_sleep(3,4)

            # 브랜드명
            brand = driver.find_element(By.CLASS_NAME, 'product-detail__sc-achptn-9.dEnNme').text
            soup2 = BeautifulSoup(driver.page_source, 'html.parser')
            
            #성별
            elements = soup2.find_all(class_='product-detail__sc-achptn-4 cobjEx')
            gender = None
            for element in elements:
                if '남성' in element.text:
                    gender = element.text
                    break
                elif '여성' in element.text:
                    gender = element.text
                    break
        
            # 가격
            try:
                main_cost = int(soup2.select_one('.product-detail__sc-1p1ulhg-7.JZAP').text.replace('원', '').replace(',', ''))
            except:
                main_cost = int(soup2.select_one('.product-detail__sc-1p1ulhg-7.jBclFn').text.replace('원', '').replace(',', ''))
            if soup2.select_one('.product-detail__sc-1p1ulhg-7.kijFAA'):
                cost = driver.find_element(By.CLASS_NAME, 'product-detail__sc-1p1ulhg-7.kijFAA').text
                try :
                    min_cost, max_cost = cost.split('~')
                    min_cost = min_cost.replace('원', '').replace(',', '')
                    max_cost = max_cost.replace('원', '').replace(',', '')
                    min_cost = int(min_cost)
                    max_cost = int(max_cost)
                except:
                    cost = cost.replace('원', '').replace(',', '')
                    min_cost = int(cost)
                    max_cost = int(cost)
            else:
                cost = driver.find_element(By.CLASS_NAME, 'product-detail__sc-1p1ulhg-7.jBxBWz').text
                cost = cost.replace('원', '').replace(',', '')
                min_cost = int(cost)
                
            # 썸네일
            sumnail = driver.find_element(By.CLASS_NAME, 'product-detail__sc-p62agb-2.cHoXWh').get_attribute('src')
            # 상품명
            title = driver.find_element(By.CLASS_NAME, 'product-detail__sc-1klhlce-3.fitNPd').text
            
            # 옵션들
            options = driver.find_elements(By.CLASS_NAME, 'product-detail__sc-1d13nsy-1.bCOoZr')
            try :
                option1 = options[0].text.replace('옵션 선택\n', '').replace('\n', ',')
                option1 = temp(option1)
            except :
                option1 = None
            try :
                option2 = options[1].text.replace('옵션 선택\n', '').replace('\n', ',')
                option2 = temp(option2)
            except :
                option2 = None
            # 이미지
            img_area = driver.find_element(By.CLASS_NAME, 'product-detail__sc-5zi22l-4.etZXLC')
            soup3 = BeautifulSoup(img_area.get_attribute('innerHTML'), 'html.parser')
            images = soup3.find_all('img')
            image_urls = [image.get('src') for image in images]
            image_urls_str = "\n".join(image_urls)  # 이미지 URL을 쉼표로 구분

            driver.close()
            driver.switch_to.window(driver.window_handles[0])
            _custom_sleep()
            rtn.append([brand, title, main_cost, min_cost, max_cost, gender, sumnail,option1, option2, product_url, image_urls_str])
        _save_excel(rtn, page)  # 이 부분을 while loop 안으로 이동
        print(f'페이지 {page} 완료')
        page += 1

    driver.quit()

if __name__ == "__main__":
    page = int(input('시작할 페이지를 입력해주세요: '))
    main(page)


# 실행파일 만들기
# pyinstaller --onefile --noconsole main.py
## 드라이버 포함일떄
# pyinstaller --onefile  main.py

# 실행파일 테스트
# pyinstaller --onefile --noconsole --debug=all main.py