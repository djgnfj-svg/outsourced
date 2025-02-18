'''
새폴더 만들기
cd 새폴더
python -m venv venv
venv\Scripts\activate
pip install openpyxl selenium requests beautifulsoup4 pyinstaller
'''

# 셀레니움 기본 드리이버 초기화
import os
import re
import time
import random
import openpyxl

from bs4 import BeautifulSoup

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By


def _driver_init():
    options = webdriver.ChromeOptions()
    options.add_argument("--disable-blink-features=AutomationControlled")  # 로봇이 아니라는 옵션 설정
    options.add_argument("disable-gpu")
    
    options.add_experimental_option("excludeSwitches", ["enable-logging"])
    options.add_experimental_option("excludeSwitches", ["enable-automation"])
    options.add_experimental_option('useAutomationExtension', False)

    driver = webdriver.Chrome(options=options)

    driver.implicitly_wait(8)
    driver.maximize_window()
    return driver

# 커스텀 함수
def _custom_sleep(min=1.3, max=2.5):
    time.sleep(random.uniform(min, max))


# 엑셀스타일
def _style_excel(ws):
    for row in ws.iter_rows(min_row=1, max_row=ws.max_row):
        for cell in row:
            cell.border = openpyxl.styles.Border(left=openpyxl.styles.Side(style='thin'), right=openpyxl.styles.Side(style='thin'), top=openpyxl.styles.Side(style='thin'), bottom=openpyxl.styles.Side(style='thin'))
    ws.auto_filter.ref = ws.dimensions
    ws.auto_filter.add_filter_column(0, ["1", "2", "3", "4", "5", "6", "7", "8", "9", "10"])
    ws.auto_filter.add_sort_condition("A2:A1000")
    

# 엑셀저장
def _save_excel(result, keyword):
    wb = openpyxl.Workbook()
    ws = wb.active
    ws.append(['제목', '번호','신규등록','시', '군', '구', '위치', '링크', '업종', '블로그리뷰', '방문자리뷰'])
    for r in result:
        ws.append(r)

    _style_excel(ws)
    wb.save(f'{keyword}_{time.strftime("%Y%m%d_%H%M%S")}.xlsx')
def clean_text(text):
    return re.sub(r'[\\\/\?\*\[\]]+', '', text)
def get_text(soup, class_name):
    element = soup.find('span', {'class': class_name})
    return element.text if element is not None else ""

def naver_map_crawling(keyword, driver):
    rtn = []
    page_count = 0
    try :
        while True:
            post_count = 0
            while True:
                try:
                    driver.switch_to.default_content()
                    driver.switch_to.frame(driver.find_element(By.ID, "searchIframe"))
                    posts = driver.find_elements(By.XPATH, '//*[@id="_pcmap_list_scroll_container"]/ul/li')
                    try :
                        post = posts[post_count]
                        if "광고" in post.text:
                            post_count += 1
                            continue
                    except IndexError:
                        break

                    # post로 포커스 이동
                    driver.execute_script("arguments[0].scrollIntoView();", post)
                    post.find_element(By.CLASS_NAME, 'place_bluelink').click()
                    _custom_sleep(0.8, 1.0)
                    driver.switch_to.default_content()
                    driver.switch_to.frame(driver.find_element(By.ID, "entryIframe"))


                    soup = BeautifulSoup(driver.page_source, 'html.parser')
                    page_404 = soup.find('div', {'class': 'FYvSc'})
                    if page_404 is not None and "찾을 수 없습니다." in page_404.text:
                        post_count += 1
                        _custom_sleep(0.3, 0.3)
                        continue
                    title = get_text(soup, 'GHAhO')
                    number = get_text(soup, 'xlx7Q')
                    location = get_text(soup, 'LDgIH')
                    A, B, C = location.split()[:3]
                    soup2 = BeautifulSoup(driver.page_source, 'html.parser')
                    p_location = 'https://map.naver.com/p/entry/place' + driver.current_url.split('/place')[1].split('?')[0]
                    
                    isopen = soup2.find('span', {'class': 'y1nCm'})
                    if isopen:
                        isopen = "신규등록"
                    else:
                        isopen = "기존등록"
                    kind = soup.find('span', {'class': 'lnJFt'})
                    if kind:
                        kind = kind.text
                    else:
                        kind = ""
                    
                    temp = soup.find('div', class_="dAsGb")
                    spans = temp.find_all('span') if temp else []
                    blog_review_count = None
                    visitor_review_count = None
                    for span in spans:
                        if '블로그' in span.text:
                            blog_review_count = clean_text(span.text).replace("블로그리뷰", "").replace(" ", "")
                        elif '방문자' in span.text:
                            visitor_review_count = clean_text(span.text).replace("방문자리뷰", "").replace(" ", "")

                    rtn.append([title, number, isopen, A, B, C,location, p_location, kind, blog_review_count, visitor_review_count])
                except Exception as e:
                    pass
                post_count += 1
            next_page = driver.find_elements(By.CLASS_NAME, 'eUTV2')[-1]
            if next_page.get_attribute('aria-disabled') == 'true':
                break
            next_page.click()
            page_count += 1
            _custom_sleep(2,3)
    except Exception as e:
        with open('naver_errorlog.txt', 'w') as f:
            f.write(str(e))
    return rtn

def daum_map_crawling(keyword, driver: webdriver.Chrome):
    rtn = []
    now_page = 1
    try :
        driver.find_element(By.CLASS_NAME, 'layer_body').click()
        temp = driver.find_element(By.ID, 'info.search.place.more')
        if temp.get_attribute('class') == 'more HIDDEN':
            pass
        else:
            temp.click()
        _custom_sleep(1,2)
        while True:
            if now_page > 5:
                now_page = 1
            suop = BeautifulSoup(driver.page_source, 'html.parser')
            posts = suop.find_all(class_='PlaceItem clickArea')
            for post in posts:
                title = post.find('a', {'class': 'link_name'}).text
                number = post.find('span', {'class': 'phone'}).text
                location = post.find('div', {'class': 'addr'}).find('p', {'data-id': 'address'}).text
                A, B, C = location.split()[:3]
                p_location = post.find('a', {'class': 'moreview'}).get('href')
                isopen = ""
                review = post.find('em', {'data-id': 'numberofreview'}).text
                kind = post.find('span', {'class': 'subcategory'}).text
                rtn.append([title, number, isopen, A,B,C, location, p_location, kind, review, ""])
            # 페이지 이동
            now_page += 1
            try:
                driver.find_element(By.ID, 'info.search.page.no{}'.format(now_page)).click()
            except:
                next_btn = driver.find_element(By.ID, 'info.search.page.next')
                if next_btn.get_attribute('class') == 'next disabled':
                    break
                next_btn.click()
            _custom_sleep(2,3)
    except Exception as e:
        with open('daum_errorlog.txt', 'w') as f:
            f.write(str(e))
    return rtn
def main():
    keyword = input("검색어를 입력하세요: ")
    driver = _driver_init()

    # 시작할때 naver_errorlog.txt, daum_errorlog.txt 파일이 있으면 삭제
    if os.path.exists('naver_errorlog.txt'):
        os.remove('naver_errorlog.txt')

    if os.path.exists('daum_errorlog.txt'):
        os.remove('daum_errorlog.txt')




    rtn_naver = []
    driver.get(f"https://map.naver.com/p/search/{keyword}")
    _custom_sleep(3,4)

    rtn_naver = naver_map_crawling(keyword, driver)

    rtn_daum = []
    driver.get(f"https://map.kakao.com/?q={keyword}")
    _custom_sleep(3,4)
    rtn_daum = daum_map_crawling(keyword, driver)

    rtn = rtn_naver + rtn_daum
    _save_excel(rtn, keyword)
    driver.quit()
    os.system('msg * "완료"')

if __name__ == "__main__":
    main()


# 실행파일 만들기
# pyinstaller --onefile main.py