import os
import re
import time
import json
import random
import openpyxl

from bs4 import BeautifulSoup

from selenium import webdriver
from selenium.webdriver.common.by import By

from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.action_chains import ActionChains

import pyperclip

def _get_secrets(name):
    with open('user.json', 'r', encoding='utf-8') as f:
        token = json.load(f)[name]
    return token

def _custom_sleep(min=1, max=2.5):
    time.sleep(random.uniform(min, max))

def _driver_init():
    options = webdriver.ChromeOptions()
    # 자기 크롬으로
    # user_data = _get_secrets('Chrome')
    # options.add_argument(f"user-data-dir={user_data}")

    options.add_argument("--disable-blink-features=AutomationControlled")  # 로봇이 아니라는 옵션 설정
    options.add_argument("disable-gpu")
    options.add_argument("user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36")
    
    options.add_experimental_option("excludeSwitches", ["enable-logging"])
    options.add_experimental_option("excludeSwitches", ["enable-automation"])
    options.add_experimental_option('useAutomationExtension', False)

    driver = webdriver.Chrome(options=options)

    driver.implicitly_wait(8)
    driver.maximize_window()
    return driver



# 엑셀스타일
def _style_excel(ws):
    for row in ws.iter_rows(min_row=2, max_row=ws.max_row, min_col=9, max_col=9):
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
def _save_excel(result, count):
    wb = openpyxl.Workbook()
    ws = wb.active
    ws.append(["상호", "부제목", "방문자리뷰수", "블로그리뷰수", "별점", "주소", "연락처", "특징", "홈페이지"])
    for r in result:
        # Remove illegal characters before appending
        r = [re.sub(r'[^\x09\x0A\x0D\x20-\x7E\x85\xA0-\uD7FF\uE000-\uFFFD]', '', s) if isinstance(s, str) else s for s in r]
        ws.append(r)

    _style_excel(ws)
    wb.save(f'강아지도_결과_{count}번째.xlsx')
    wb.close()

def clean_text(text):
    return re.sub(r'[\\\/\?\*\[\]]+', '', text)

def login(driver): 
    _custom_sleep()
    taps = driver.find_elements(By.CLASS_NAME, 'menu_item')
    for tap in taps:
        if "로그인" in tap.text:
            tap.click()
            break
    _custom_sleep()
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
    os.system("msg * 로그인 완료했습니다. 60초뒤에 작업을 시작합니다. 다른 인증창이있다면 수동으로 인증해주세요.")
    _custom_sleep(60,60)

def main():
    main_count = 0
    while True:
        # 로그인 탭으로 전환
        driver = _driver_init()
        driver.get("https://campaign.naver.com/puppymap/")
        _custom_sleep()

        maps = driver.find_elements(By.XPATH, '//*[@id="new"]/div/ul/li')
        try :
            map = maps[main_count]
        except IndexError:
            break

        # 새탭에서 열기
        url = map.find_element(By.TAG_NAME, "a").get_attribute("href")
        driver.execute_script(f"window.open('{url}');")
        driver.switch_to.window(driver.window_handles[1])
        _custom_sleep(6, 7)
        login(driver)
        
        # 작업
        rtn = []
        post_count = 0
        while True:
            driver.switch_to.frame(driver.find_element(By.ID, "myPlaceBookmarkListIframe"))
            _custom_sleep(2, 3)
            try:
                post = driver.find_elements(By.CLASS_NAME, "_place_info_card_jfe2v_1")[post_count]
            except IndexError:
                break
            
            post.click()
            driver.execute_script("arguments[0].scrollIntoView();", post)
            
            # 알람 확인
            alert = BeautifulSoup(driver.page_source, 'html.parser').find('div', class_="_popup_wrapper_1dlvo_1 _show_1dlvo_8")
            if alert:
                _custom_sleep(2, 3)
                driver.find_element(By.CLASS_NAME, "_clickable_1u34a_1._popup_button_1dlvo_69._emphasis_1dlvo_79").click()
                _custom_sleep(2, 3)
                post_count += 1
                driver.switch_to.default_content()
                continue
            
            _custom_sleep(2, 3)
            driver.switch_to.default_content()
            driver.switch_to.frame(driver.find_element(By.ID, "entryIframe"))
            # 데이터 수집
            soup = BeautifulSoup(driver.page_source, 'html.parser')
            title = soup.find('span', class_="Fc1rA")
            title = clean_text(title.text) if title else None

            sub_title = soup.find('div', class_="rt2Wo")
            sub_title = clean_text(sub_title.text) if sub_title else None

            main_page = soup.find('a', {'class': 'place_bluelink CHmqa'})
            if main_page is not None and "youtube" not in main_page['href'] and "blog" not in main_page['href'] and "cafe" not in main_page['href'] and "instagram" not in main_page['href'] and "facebook" not in main_page['href'] and "naver" not in main_page['href']:
                page_url = main_page['href']
            else:
                page_url = ""
            temp = soup.find('div', class_="dAsGb")
            spans = temp.find_all('span') if temp else []
            blog_review_count = None
            visitor_review_count = None
            star_count = None
            for span in spans:
                if re.search(r'별점\d', span.text):
                    star_count = clean_text(span.text).replace("별점", "").replace(" ", "")
                elif '블로그' in span.text:
                    blog_review_count = clean_text(span.text).replace("블로그리뷰", "").replace(" ", "")
                elif '방문자' in span.text:
                    visitor_review_count = clean_text(span.text).replace("방문자리뷰", "").replace(" ", "")


            address = soup.find('span', class_="LDgIH")
            address = clean_text(address.text) if address else None

            contact = soup.find('span', class_="xlx7Q")
            contact = clean_text(contact.text) if contact else None

            features = soup.find('div', class_="xPvPE")
            features = clean_text(features.text) if features else None
                        
            rtn.append([title, sub_title, visitor_review_count, blog_review_count, star_count, address, contact, features, page_url])
            driver.switch_to.default_content()
            post_count += 1
        _save_excel(rtn, str(main_count+1)+"번째")
        os.system(f"msg * {main_count+1} / {len(maps)}번째 완료, 메모리 초기화를 위해서 20초뒤에 크롬을 재시작합니다.")

        main_count += 1
        driver.close()
        driver.switch_to.window(driver.window_handles[0])
        driver.close()
        driver.quit()
        _custom_sleep(15, 20)
    os.system("msg * 모든작업완료")

if __name__ == "__main__":
    main()