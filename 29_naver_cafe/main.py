#셀레니움  기본시작
'''
새폴더 만들기
cd 새폴더
python -m venv venv
venv\Scripts\activate
pip install openpyxl selenium requests beautifulsoup4 pyinstaller pyperclip
pip install https://github.com/pyinstaller/pyinstaller/archive/develop.tar.gz
'''

# 셀레니움 기본 시작

# 셀레니움 기본 드리이버 초기화
import time
import random
import json
import openpyxl
import pyperclip

from bs4 import BeautifulSoup

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.action_chains import ActionChains
from selenium.common.exceptions import NoSuchElementException

# 커스텀 함수
def _custom_sleep(min=1, max=2.5):
    time.sleep(random.uniform(min, max))

def _get_secrets(name):
    with open('user.json', 'r', encoding='utf-8') as f:
        token = json.load(f)[name]
    return token

def _driver_init():
    options = webdriver.ChromeOptions()
    options.add_experimental_option("excludeSwitches", ["enable-logging"])
    options.add_experimental_option('useAutomationExtension', True)
    options.add_experimental_option('excludeSwitches', ['enable-automation'])
    # 로봇 아님
    # user_data = _get_secrets('Chrome')
    # options.add_argument(f"user-data-dir={user_data}")
    options.add_argument("user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/58.0.3029.110 Safari/537.3")

    options.add_argument("disable-blink-features=AutomationControlled")
    options.add_argument("disable-gpu")
    options.add_argument('--disable-extensions')
    options.add_argument('--start-maximized')
    options.add_argument('--disable-infobars')
    options.add_argument('--disable-dev-shm-usage')
    options.add_argument('--no-sandbox')
    options.add_argument('--disable-extensions')
    options.add_argument('--disable-dev-shm-usage')


    driver = webdriver.Chrome(options=options)

    driver.implicitly_wait(8)
    driver.maximize_window()
    return driver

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
    ws.append(['키워드', '주소', '닉네임', '댓글내용'])
    for r in result:
        ws.append(r)

    _style_excel(ws)
    wb.save(f'result_{keyword}.xlsx')

def login(driver):
    driver.find_element(By.CLASS_NAME, "tit-action").click()
    _custom_sleep(4,5)

    current_window_handle = driver.current_window_handle
    for window_handle in driver.window_handles:
        if window_handle != current_window_handle:
            driver.switch_to.window(window_handle)
            break

    
    id = _get_secrets("ID")
    pw = _get_secrets("PW")
    if id == None or pw == None:
        raise
    driver.find_element(By.ID, 'id').click()
    pyperclip.copy(id)
    actions = ActionChains(driver)
    actions.key_down(Keys.CONTROL).send_keys('v').key_up(Keys.CONTROL).perform()
    _custom_sleep(3,4)

    driver.find_element(By.ID, 'pw').click()
    pyperclip.copy(pw)
    actions = ActionChains(driver)
    actions.key_down(Keys.CONTROL).send_keys('v').key_up(Keys.CONTROL).perform()

    _custom_sleep()
    driver.find_element(By.CLASS_NAME, 'btn_login').click()
    _custom_sleep(4,5)

    driver.switch_to.window(current_window_handle)
    _custom_sleep(1, 2)

def main():
    keyword = input("키워드를 입력해 주세요 :")
    end_page = int(input("몇 페이지까지 크롤링 하시겠습니까(페이지당 15개)? 숫자만 입력해 주세요 :"))
    driver = _driver_init()
    driver.get("https://cafe.naver.com/malltail?iframe_url=/MyCafeIntro.nhn%3Fclubid=21820768")
    _custom_sleep()
    
    login(driver)

    driver.find_element(By.ID, 'topLayerQueryInput').click()
    pyperclip.copy(keyword)
    actions = ActionChains(driver)
    actions.key_down(Keys.CONTROL).send_keys('v').key_up(Keys.CONTROL).perform()
    _custom_sleep(3, 5)
    # 엔터추가
    actions.send_keys(Keys.ENTER).perform()
    _custom_sleep(3, 5)
    
    rtn = []
    now_page = 1
    while True:
        # 종료조건 TODO : 날짜나 페이지 수
        if now_page > end_page:
            break
        # iframe으로 변경
        driver.switch_to.default_content()
        driver.switch_to.frame('cafe_main')
        posts = driver.find_elements(By.CLASS_NAME, 'inner_list')
        for post in posts:
            soup = BeautifulSoup(post.get_attribute('innerHTML'), 'html.parser')
            if soup.find('a', class_='cmt') is None:
                continue
            post_url = post.find_element(By.TAG_NAME, 'a').get_attribute('href')
            
            driver.execute_script(f'window.open("{post_url}");')
            driver.switch_to.window(driver.window_handles[1])
            _custom_sleep(3, 4)


            driver.switch_to.default_content()
            driver.switch_to.frame('cafe_main')
            try :
                comment_area = driver.find_element(By.CLASS_NAME, 'comment_list')
            except NoSuchElementException:
                driver.close()
                driver.switch_to.window(driver.window_handles[0])
                driver.switch_to.default_content()
                driver.switch_to.frame('cafe_main')
                _custom_sleep(3, 4)
                continue

            comments = comment_area.find_elements(By.XPATH, './li')
            for comment in comments:
                if ('https' in comment.text or 'http' in comment.text) and 'https://open.kakao.com' not in comment.text:
                    rtn.append([keyword, driver.current_url, comment.find_element(By.CLASS_NAME, 'comment_nick_box').text,comment.find_element(By.CLASS_NAME, 'comment_text_box').text])

            driver.close()
            driver.switch_to.window(driver.window_handles[0])
            driver.switch_to.default_content()
            driver.switch_to.frame('cafe_main')
            _custom_sleep(3, 4)
        # 다음페이지
        pages = driver.find_element(By.CLASS_NAME, 'prev-next').find_elements(By.TAG_NAME, 'a')
        for page in pages:
            if page.text == str(now_page + 1):
                page.click()
                now_page += 1
                break
        else:
            for page in pages:
                if page.text == '다음':
                    page.click()
                    now_page += 1
                    break
            else:
                break
        _custom_sleep()
    _save_excel(rtn, keyword)
    
    driver.quit()
if __name__ == "__main__":
    main()


# 실행파일 만들기
# pyinstaller  --onefile main.py
