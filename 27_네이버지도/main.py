#셀레니움  기본시작
'''
새폴더 만들기
cd 새폴더
python -m venv venv
venv\Scripts\activate
pip install openpyxl selenium requests beautifulsoup4
pip install https://github.com/pyinstaller/pyinstaller/archive/develop.tar.gz
'''

# 셀레니움 기본 시작

# 셀레니움 기본 드리이버 초기화
import time
import random
import json
import openpyxl

from bs4 import BeautifulSoup

from selenium import webdriver
from selenium.webdriver.common.by import By

def _driver_init():
    options = webdriver.ChromeOptions()
    # 자기 크롬으로
    user_data = _get_secrets('Chrome')
    options.add_argument(f"user-data-dir={user_data}")

    options.add_argument("--disable-blink-features=AutomationControlled")  # 로봇이 아니라는 옵션 설정
    options.add_argument("disable-gpu")
    options.add_argument("user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36")
    # options.add_argument("headless")
    
    options.add_experimental_option("excludeSwitches", ["enable-logging"])
    options.add_experimental_option("excludeSwitches", ["enable-automation"])
    options.add_experimental_option('useAutomationExtension', False)

    driver = webdriver.Chrome(options=options)

    driver.implicitly_wait(8)
    driver.maximize_window()
    return driver

# 커스텀 함수
def _custom_sleep(min=1, max=2.5):
    time.sleep(random.uniform(min, max))

def _get_secrets(name):
    with open('user.json', 'r', encoding='utf-8') as f:
        token = json.load(f)[name]
    return token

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
def _save_excel(result, count):
    wb = openpyxl.Workbook()
    ws = wb.active
    ws.append(["상호", "부제목", "방문자리뷰수", "블로그리뷰수", "주소", "연락처", "특징"])
    for r in result:
        ws.append(r)

    _style_excel(ws)
    wb.save(f'result_{count}.xlsx')
    wb.close()


def main():
    driver = _driver_init()
    driver.get("https://campaign.naver.com/puppymap/")
    _custom_sleep()

    maps = driver.find_elements(By.CLASS_NAME, "items")
    count = 0
    for map in maps[count:]:
        rtn = []
        url = map.find_element(By.TAG_NAME, "a").get_attribute("href")
        # 새탭에서 열기
        driver.execute_script(f"window.open('{url}');")
        # 탭전환
        driver.switch_to.window(driver.window_handles[1])
        _custom_sleep(5, 8)
        # 작업
        while True:
            #프레임 전환
            #현재프레임 확인
            driver.switch_to.frame(driver.find_element(By.ID, "myPlaceBookmarkListIframe"))
            _custom_sleep(2, 3)
            try:
                post = driver.find_elements(By.CLASS_NAME, "_place_info_card_jfe2v_1")
            except IndexError:
                break
            
            #post로 화면이동
            post.click()
            driver.execute_script("arguments[0].scrollIntoView();", post)
            alert = BeautifulSoup(driver.page_source, 'html.parser').find('div', class_="_popup_wrapper_1dlvo_1 _show_1dlvo_8")

            if alert:
                _custom_sleep(2, 3)
                driver.find_element(By.CLASS_NAME, "_clickable_1u34a_1._popup_button_1dlvo_69._emphasis_1dlvo_79").click()
                _custom_sleep(2, 3)
                post_count += 1
                driver.switch_to.default_content()
                continue
            
            _custom_sleep(2, 3)
            # 프레임 전환
            driver.switch_to.default_content()
            driver.switch_to.frame(driver.find_element(By.ID, "entryIframe"))
            soup = BeautifulSoup(driver.page_source, 'html.parser')

            title = soup.find('span', class_="Fc1rA")
            title = title.text if title else None

            sub_title = soup.find('div', class_="rt2Wo")
            sub_title = sub_title.text if sub_title else None

            temp = soup.find('div', class_="dAsGb")
            spans = temp.find_all('span') if temp else []

            visitor_review_count = spans[0].text if spans else None
            blog_review_count = spans[1].text if len(spans) > 1 else None

            address = soup.find('span', class_="LDgIH")
            address = address.text if address else None

            contact = soup.find('span', class_="xlx7Q")
            contact = contact.text if contact else None

            features = soup.find('div', class_="xPvPE")
            features = features.text if features else None
            
            rtn.append([title, sub_title, visitor_review_count, blog_review_count, address, contact, features])
            driver.switch_to.default_content()
            post_count += 1
            _custom_sleep()
        driver.close()
        driver.switch_to.window(driver.window_handles[0])        
        _custom_sleep(2, 3)
        _save_excel(rtn, str(count))
    driver.quit()
if __name__ == "__main__":
    main()


# 실행파일 만들기
# pyinstaller --onefile --noconsole main.py
## 드라이버 포함일떄
# pyinstaller --onefile --noconsole --add-binary "chromedriver.exe;." main.py

# 실행파일 테스트
# pyinstaller --onefile --noconsole --debug=all main.py