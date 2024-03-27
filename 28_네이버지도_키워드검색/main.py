'''
새폴더 만들기
cd 새폴더
python -m venv venv
venv\Scripts\activate
pip install openpyxl selenium requests beautifulsoup4 pyinstaller
pip install https://github.com/pyinstaller/pyinstaller/archive/develop.tar.gz
'''

# 셀레니움 기본 드리이버 초기화
import time
import random
import openpyxl

from bs4 import BeautifulSoup

from selenium import webdriver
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
def _custom_sleep(min=1.5, max=2.5):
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
    ws.append(['날짜', '키워드', '순위', '업체명', '홈페이지'])
    for r in result:
        ws.append(r)

    _style_excel(ws)
    wb.save(f'{keyword}_{time.strftime("%Y%m%d_%H%M%S")}.xlsx')


def main():
    keyword = input("검색어를 입력하세요: ")

    driver = _driver_init()
    driver.get(f"https://map.naver.com/p/search/{keyword}")
    _custom_sleep(7,8)
    driver.find_element(By.CLASS_NAME, 'btn_widget_zoom.zoom_out').click()
    _custom_sleep(1,2)
    
    lank = 1
    today = time.strftime("%Y%m%d")
    rtn = []
    page_count = 0
    while True:
        post_count = 0
        while True:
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
            _custom_sleep()
            driver.switch_to.default_content()
            driver.switch_to.frame(driver.find_element(By.ID, "entryIframe"))
            _custom_sleep()


            soup2 = BeautifulSoup(driver.page_source, 'html.parser')
            page_404 = soup2.find('div', {'class': 'FYvSc'})
            if page_404 is not None and "찾을 수 없습니다." in page_404.text:
                post_count += 1
                _custom_sleep()
                continue

            title = driver.find_element(By.CLASS_NAME, 'Fc1rA').text
            # 만약 이전에 눌렀던것과 같은것이 있다면 새로고침이후 페이지 이동
            if len(rtn) > 1 and rtn[-1][3] == driver.find_element(By.CLASS_NAME, 'Fc1rA').text:
                driver.refresh()
                _custom_sleep(4,5)
                for _ in range(page_count):
                    driver.switch_to.default_content()
                    driver.switch_to.frame(driver.find_element(By.ID, "searchIframe"))
                    driver.find_elements(By.CLASS_NAME, 'eUTV2')[-1].click()
                    _custom_sleep(4,5)
                continue
            _custom_sleep()
            soup = BeautifulSoup(driver.page_source, 'html.parser')
            # 홈페이지 링크를 찾습니다.
            homepages = soup.find_all('a', {'class': 'place_bluelink iBUwB'})
            for homepage in homepages:
                if "홈페이지" in homepage.text:
                    page_url = homepage['href']
                    break
            else:
                main_page = soup.find('a', {'class': 'place_bluelink CHmqa'})
                if main_page is not None and "youtube" not in main_page['href'] and "blog" not in main_page['href'] and "cafe" not in main_page['href'] and "instagram" not in main_page['href'] and "facebook" not in main_page['href'] and "naver" not in main_page['href']:
                    page_url = main_page['href']
                else:
                    page_url = ""
            rtn.append([today, keyword, lank, title, page_url])
            post_count += 1
            lank += 1
        # 페이지 넘어가기
        next_page = driver.find_elements(By.CLASS_NAME, 'eUTV2')[-1]
        if next_page.get_attribute('aria-disabled') == 'true':
            break
        next_page.click()
        page_count += 1
        _custom_sleep(4,5)
    _save_excel(rtn, keyword)
    driver.quit()
if __name__ == "__main__":
    main()


# 실행파일 만들기
# pyinstaller main.py