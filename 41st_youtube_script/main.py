#셀레니움  기본시작
'''
python -m venv venv
venv\Scripts\activate
pip install openpyxl selenium requests beautifulsoup4 pyinstaller
'''
# 셀레니움 기본 드리이버 초기화
import os
import time
import json
import random
import openpyxl

from selenium import webdriver
from selenium.webdriver.common.by import By

from bs4 import BeautifulSoup
from selenium.webdriver.common.keys import Keys
from selenium.common.exceptions import NoSuchElementException
from datetime import datetime

def _driver_init():
    options = webdriver.ChromeOptions()
    # 자기 크롬으로
    # user_data = _get_secrets('Chrome')
    # options.add_argument(f"user-data-dir={user_data}")
    
    # options.add_argument("headless")
    options.add_experimental_option("excludeSwitches", ["enable-logging"])
    options.add_argument("disable-gpu")
    options.add_experimental_option('useAutomationExtension', False)
    options.add_argument('--mute-audio')
    options.add_argument("--disable-blink-features=AutomationControlled")

    driver = webdriver.Chrome(options=options)

    driver.implicitly_wait(8)
    driver.maximize_window()
    _custom_sleep()
    return driver

# 커스텀 함수
def _custom_sleep(min=1, max=2.5):
    time.sleep(random.uniform(min, max))

def _get_secrets(name, file_name='time.json'):
    with open(file_name, 'r', encoding='utf-8') as f:
        token = json.load(f)[name]
    return token

def get_trand():
    try:
        keyword_choice = int(input("1. 키워드 입력 2. 최근트렌드 : "))
        keyword_count = int(input("키워드 수: (최대 30개) : "))
        article_count = int(input("영상 갯수: (최대 7개) : "))
        # keyword_choice = 2
        # keyword_count = 30
        # article_count = 2
        if keyword_count > 30 or article_count > 7:
            os.system("msg * 최대 수를 초과했습니다.")
            return
        if keyword_choice not in [1, 2]:
            os.system("msg * 잘못된 입력입니다.")
            return
        if article_count < 1 or keyword_count < 1:
            os.system("msg * 최소 수 미달 입니다.")
            return
    except:
        os.system('msg * "잘못된 입력입니다."')
        return
    

    keywords = []
    if keyword_choice == 1:
        with open('keywords.txt', 'r', encoding='utf-8') as f:
            keywords = f.read().splitlines()[:keyword_count]
        _custom_sleep()
    elif keyword_choice == 2:
        driver = _driver_init()
        driver.get("https://rank.ezme.net/diff/")
        _custom_sleep()
        driver.find_element(By.CLASS_NAME, 'g-recaptcha').click()
        _custom_sleep(5, 6)

        soup = BeautifulSoup(driver.page_source, 'html.parser')
        _keywords = soup.find_all('tbody')[0].find_all('tr')
        if _keywords == []:
            _keywords = soup.find_all('tbody')[1].find_all('tr')
        count = 0
        for keyword in _keywords:
            for point in keyword.find_all('td')[2:]:
                if count == keyword_count:
                    break
                count += 1
                if point.find('span') is not None:
                    point = point.text.replace(point.find('span').text, '')
                else :
                    point = point.text
                keywords.append(point)
        driver.close()
        driver.quit()

    return keywords, article_count

# 엑셀저장
def _save_excel(result, file_name='result.xlsx', tap_name=None):
    file_root = './'

    try:
        wb = openpyxl.load_workbook(file_root + file_name)
    except FileNotFoundError:
        wb = openpyxl.Workbook()

    if tap_name not in wb.sheetnames:
        ws = wb.create_sheet(tap_name)
        if 'Sheet' in wb.sheetnames:
            wb.remove(wb['Sheet'])
    else:
        ws = wb[tap_name]
    ws.append(['키워드', '링크', '소스', '제목', '스크립트'])
    
    for r in result:
        ws.append(r)

    # _style_excel(ws)
    wb.save(f'{file_root + time.strftime("%Y%m%d_%H%M") + "_" + file_name}')

def _souce(url):
    a = url.split('/')[-1].split('=')
    temp = "https://www.youtube.com/embed/" + a[-1]
    return f'<iframe width="560" height="315" src="{temp}" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>'

def _main_logic():
    rtn = []
    keywords, article_count = get_trand()
    # 메인 로직
    driver = _driver_init()
    main_keyword_count = 0
    for keyword in keywords:
        if str(keyword):
            keyword = str(keyword)
        else :
            keyword = keyword.text
        driver.get(f"https://www.youtube.com/results?search_query={keyword}")
        _custom_sleep(8,9)
        # 위의 영상 들어가기
        now_keyword_count = 0
        for i in range(20):
            if now_keyword_count >= article_count:
                break

            try :
                video = driver.find_element(By.XPATH, f'//*[@id="contents"]/ytd-video-renderer[{i+1}]')
                driver.execute_script("arguments[0].scrollIntoView();", video)
                _custom_sleep(1,2)
            except NoSuchElementException:
                break

            try:
                video_time = video.find_element(By.CLASS_NAME, 'badge-shape-wiz__text').text
            except NoSuchElementException:
                continue
            if video_time == '':
                continue

            # 비교할 시간 범위를 datetime 객체로 변환
            if video_time == '라이브':
                continue
            if video_time == 'SHORTS':
                continue
            try:
                # 시도: "H:M" 형식으로 변환
                video_time_obj = datetime.strptime(video_time, "%M:%S")
            except ValueError:
                try:
                    # 시도: "H:M:S" 형식으로 변환
                    video_time_obj = datetime.strptime(video_time, "%H:%M:%S")
                except ValueError:
                    try:
                        # 시도: "M:S" 형식으로 변환
                        video_time_obj = datetime.strptime(video_time, "%M:%S")
                    except ValueError:
                        # 시도: "S" 형식으로 변환
                        video_time_obj = datetime.strptime(video_time, "%S")

            min_time = datetime.strptime(_get_secrets('min_time'), "%M:%S")
            max_time = datetime.strptime(_get_secrets('max_time'), "%M:%S")
            
            # 비교
            if video_time_obj < min_time or video_time_obj > max_time:
                continue
                
            temp_url = video.find_element(By.ID, 'video-title').get_attribute('href')
            driver.execute_script(f"window.open('{temp_url}');")
            driver.switch_to.window(driver.window_handles[1])
            _custom_sleep(2,3)

            # 키보드 페이지 다운
            driver.find_element(By.TAG_NAME, 'body').send_keys(Keys.PAGE_DOWN)
            _custom_sleep(4,5)
            # 전체보기 클릭
            element = driver.find_element(By.XPATH, '//*[@id="snippet"]')
            driver.execute_script("arguments[0].click();", element)
            _custom_sleep(2,3)
            a= driver.find_elements(By.XPATH, '//*[@id="primary-button"]/ytd-button-renderer/yt-button-shape/button')
            for i in a:
                if i.text == '스크립트 표시':
                    driver.execute_script("arguments[0].click();", i)
                    break
            _custom_sleep(2,3)
            link = driver.current_url
            title = driver.find_element(By.XPATH, '//*[@id="title"]/h1/yt-formatted-string').text
            try :
                script = driver.find_element(By.ID, 'segments-container').text
            except:
                script = '스크립트없음'

            # 소스
            souce = _souce(link)
            rtn.append([keyword, link, souce, title, script])
            now_keyword_count += 1
            driver.close()
            driver.switch_to.window(driver.window_handles[0])
            _custom_sleep(2,3)
        #메모리 초기화
        # 키워드를 10개이상 했다면 메모리 초기화
        main_keyword_count += 1
        if main_keyword_count >= 10:
            driver.delete_all_cookies()
            driver.execute_script('window.localStorage.clear();')
            driver.execute_script('window.sessionStorage.clear();')
            driver.close()
            driver.quit()
            _custom_sleep(10, 20)
            driver = _driver_init()
            main_keyword_count = 0
#TODO : 메모리 확인해보셈
    driver.quit()
    return rtn

def main():
    _custom_sleep()
    rtn = _main_logic()    
    _save_excel(rtn)
if __name__ == "__main__":
    main()


# 실행파일 만들기
# pyinstaller --onefile main.py