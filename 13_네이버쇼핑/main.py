import time
import random
import openpyxl
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.common.exceptions import NoSuchElementException
from bs4 import BeautifulSoup

def _driver_init():
    options = webdriver.ChromeOptions()
    options.add_experimental_option("excludeSwitches", ["enable-logging"])
    options.add_argument("disable-gpu")
    # options.add_argument("headless")

    driver = webdriver.Chrome(options=options)
    driver.implicitly_wait(8)
    driver.maximize_window()
    return driver

# 커스텀 함수
def _custom_sleep(min=1, max=3):
    time.sleep(random.uniform(min, max))

# 엑셀스타일
def _style_excel(ws):
    for row in ws.iter_rows(min_row=2, max_row=ws.max_row, min_col=1, max_col=1):
        for cell in row:
            cell.hyperlink = cell.value
            cell.style = "Hyperlink"
    for row in ws.iter_rows(min_row=2, max_row=ws.max_row, min_col=6, max_col=6):
        for cell in row:
            cell.hyperlink = cell.value
            cell.style = "Hyperlink"
    for row in ws.iter_rows(min_row=1, max_row=ws.max_row):
        for cell in row:
            cell.border = openpyxl.styles.Border(left=openpyxl.styles.Side(style='thin'), right=openpyxl.styles.Side(style='thin'), top=openpyxl.styles.Side(style='thin'), bottom=openpyxl.styles.Side(style='thin'))
    ws.auto_filter.ref = ws.dimensions
    ws.auto_filter.add_filter_column(0, ["1", "2", "3", "4", "5", "6", "7", "8", "9", "10"])
    ws.auto_filter.add_sort_condition("A2:A1000")

# 엑셀저장
def _save_excel(file, result):
    file.remove(file[file.sheetnames[1]])
    file.create_sheet('결과물')
    ws = file[file.sheetnames[1]]
    ws.append(['상품URL', '상품명', '등록일', '카테고리', '리뷰', '썸네일 이미지 주소', '쇼핑몰명'])
    for r in result:
        ws.append(r)
    _style_excel(ws)
    file.save('네이버카테고리소싱기.xlsx')


def main(driver: webdriver.Chrome):
    
    # 1. URL 가져오기
    file = openpyxl.load_workbook('네이버카테고리소싱기.xlsx')
    # 첫번쨰 시트 가져오기
    ws = file[file.sheetnames[0]]
    urls = []
    result = []
    for row in ws.iter_rows(min_row=1, max_row=ws.max_row, min_col=1, max_col=1):
        for cell in row:
            if cell.value == None:
                break
            urls.append(cell.value)


    for url in urls:
        if url == None:
            break
        if 'https://search.shopping.naver.com' not in url:
            raise ValueError('네이버 쇼핑몰 URL이 아닙니다.')
    for url in urls:
        driver.get(url)
        _custom_sleep(2,3)

        # 3. 스크롤 다운 10번정도 하기
        for _ in range(10):
            driver.execute_script('window.scrollTo(0, document.body.scrollHeight);')
            _custom_sleep(1,2)
        _custom_sleep(2,3)

        # 4. 상품정보 가져오기
        posts = driver.find_elements(By.XPATH, '//*[@id="content"]/div[1]/div[2]/div/div')
        for post in posts:
            review_count = 0

            driver.execute_script("arguments[0].scrollIntoView(true);", post)
            url = post.find_element(By.XPATH, './div/div/div[1]/div/a').get_attribute('href')
            name = post.find_element(By.XPATH, './div/div/div[2]/div[1]/a').text
            categorys = post.find_elements(By.XPATH, './div/div/div[2]/div[3]/span')
            category = ''
            category = ' > '.join(c.text for c in categorys)
            temp = post.find_element(By.XPATH, './div/div/div[2]/div[5]')
            bs4 = temp.get_attribute('innerHTML')
            # a태그가 없으면 리뷰가 없는것
            bs4 = bs4.split('<a')
            if len(bs4) >= 4:
                try :
                    review_count = post.find_element(By.XPATH, './div/div/div[2]/div[5]/a').text
                    updated = post.find_element(By.XPATH, './div/div/div[2]/div[5]/span[1]').text
                except NoSuchElementException:
                    try :
                        review_count = post.find_element(By.XPATH, './div/div/div[2]/div[5]/span[1]/a/span[2]').text
                        updated = post.find_element(By.XPATH, './div/div/div[2]/div[5]/span[2]').text
                    except NoSuchElementException:
                        review_count = post.find_element(By.XPATH, './div/div/div[2]/div[5]/span[1]').text
                        updated = post.find_element(By.XPATH, './div/div/div[2]/div[5]/span[2]').text
            else:
                review_count = 0
            if '톡톡' in str(review_count):
                try : 
                    review_count = post.find_element(By.XPATH, './div/div/div[2]/div[5]/a[1]').text
                    if '톡톡' in str(review_count):
                        review_count = 0
                except NoSuchElementException:
                    review_count = 0
            
            if '별점' in str(review_count):
                try : 
                    _review_count = post.find_element(By.XPATH, './div/div/div[2]/div[5]/a/em').text
                    review_count = '리뷰 ' + _review_count
                except NoSuchElementException:
                    review_count = 0

            temp_img_url = post.find_element(By.XPATH, './div/div/div[1]/div/a').get_attribute('innerHTML')
            # 이미지가 없는것
            if len(temp_img_url.split('<img')) == 1:
                img_url = '이미지를 찾을 수 없습니다.'
            else:
                img_url = post.find_element(By.XPATH, './div/div/div[1]/div/a/img').get_attribute('src')

            # 3번째 div를 가져와서 클래스를 확인 각각 다른 전략을 사용해야함
            brand_area = post.find_element(By.XPATH, './div/div/div[3]')
            brand_area_class = brand_area.get_attribute('class')
            if brand_area_class == 'adProduct_mall_area__H952t':
                temp2 = brand_area.find_element(By.XPATH, './div[1]/a[1]')
                temp3 = temp2.get_attribute('innerHTML')
                # a태그가 없으면 이미지가 있는것
                if len(temp3.split('<img')) == 1:
                    brand = temp3
                else:
                    brand = temp2.find_element(By.XPATH, './img').get_attribute('alt')

            elif brand_area_class == 'product_mall_area___f3wo':
                temp2 = brand_area.get_attribute('innerHTML')
                soup = BeautifulSoup(temp2, 'html.parser')
                test = soup.select_one('.product_mall_list__RU42O')

                if test is not None:
                    brand = brand_area.find_element(By.XPATH, './ul/li[1]/a').get_attribute('title')
                else:
                    temp2 = brand_area.find_element(By.XPATH, './div[1]/a[1]')
                    temp3 = temp2.get_attribute('innerHTML')
                    # a태그가 없으면 이미지가 있는것
                    if len(temp3.split('<img')) == 1:
                        brand = temp3
                    else:
                        brand = temp2.find_element(By.XPATH, './img').get_attribute('alt')

            result.append([url, name, updated, category, review_count, img_url, brand])

                    
        _custom_sleep(2,3)
    _save_excel(file, result)

if __name__ == "__main__":
    driver = _driver_init()
    main(driver)
    driver.quit()


# 실행파일 만들기
# pyinstaller --onefile --noconsole main.py
## 드라이버 포함일떄
# pyinstaller --onefile --noconsole --add-binary "chromedriver.exe;." main.py

# 실행파일 테스트
# pyinstaller --onefile --noconsole --debug=all main.py