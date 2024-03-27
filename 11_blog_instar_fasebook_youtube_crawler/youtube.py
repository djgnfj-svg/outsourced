import re

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.common.exceptions import NoSuchElementException
from PySide6.QtWidgets import QTableWidgetItem

from datetime import datetime, timedelta
import re

def _drvier_init():
    options = webdriver.ChromeOptions()
    options.add_experimental_option("excludeSwitches", ["enable-logging"])
    user_agent = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/121.0.0.0 Safari/537.36"
    options.add_argument(f'user-agent={user_agent}')
    options.add_argument('--mute-audio')


    driver = webdriver.Chrome(options=options)
    driver.implicitly_wait(10)
    driver.maximize_window()
    return driver
from util import _custom_sleep

def convert_to_year(input_date):
    current_time = datetime.now()
    hours_ago_match = re.search(r'(\d+)시간전', input_date)
    
    if hours_ago_match:
        hours_ago = int(hours_ago_match.group(1))
        corrected_date = current_time - timedelta(hours=hours_ago)
    else:
        try:
            corrected_date = datetime.strptime(input_date, '%Y. %m. %d.')
        except ValueError:
            return None  # 입력 형식 오류 시 None 반환

    return corrected_date.year

def compare_year(input_date, target_year):
    input_year = convert_to_year(input_date)
    
    if input_year is None:
        return "입력 형식이 올바르지 않습니다."
    
    if input_year == target_year:
        return 1  # 입력받은 데이터의 년도가 target_year와 같음
    elif input_year < target_year:
        return 2  # 입력받은 데이터의 년도가 target_year보다 작음
    else:
        return 3  # 입력받은 데이터의 년도가 target_year보다 큼
def youtube(driver, main_window, url):
    rtn = []
    driver.get(url+ "/videos")
    _custom_sleep()

    log_index = 0
    last = 0
    is_mute = False
    init_count = 0
    while True:
        video_list = driver.find_elements(By.XPATH, '//*[@id="contents"]/ytd-rich-item-renderer')[last:]
        for i, video in enumerate(video_list):
            driver.execute_script("arguments[0].scrollIntoView();", video)
            _custom_sleep(0.5, 0.8)

            title = video.find_element(By.ID, "video-title-link").text
            link = video.find_element(By.ID, "video-title-link").get_attribute('href')
            driver.execute_script(f"window.open('{link}&autoplay=0');")
            driver.switch_to.window(driver.window_handles[1])
   
            _custom_sleep(3,4)
            if not is_mute:
                driver.find_element(By.TAG_NAME, 'body').send_keys("m")
                _custom_sleep(0.5, 0.8)
                is_mute = True
            
            try :
                driver.find_element(By.XPATH, '//*[@id="expand"]').click()
            except NoSuchElementException:
                driver.refresh()
                _custom_sleep(4,5)
            _custom_sleep(0.5, 0.8)

            update_date = driver.find_element(By.XPATH, '//*[@id="info"]/span[3]').text
            if compare_year(update_date, int(main_window.year_combo.currentText())) == 2:
                driver.close()
                driver.switch_to.window(driver.window_handles[0])
                _custom_sleep()
                return rtn
            elif compare_year(update_date, int(main_window.year_combo.currentText())) == 3:
                init_count += 1
                driver.close()
                driver.switch_to.window(driver.window_handles[0])
                _custom_sleep()
                continue
            
            # 조회수
            _view_count = driver.find_element(By.XPATH, '//*[@id="info"]/span[1]').text
            view_count = re.sub(r'[^0-9,]', '', _view_count)
            try :
                content = driver.find_element(By.XPATH, '//*[@id="description-inline-expander"]/yt-attributed-string').text
            except NoSuchElementException:
                content = ""

            # 키보드 입력하기 페이지 다운
            for _ in range(3):
                driver.find_element(By.TAG_NAME, 'body').send_keys(Keys.PAGE_DOWN)
                _custom_sleep(1,1.5)
            _custom_sleep(2, 2.5)
            try :
                coment_count = driver.find_element(By.XPATH, '//*[@id="count"]/yt-formatted-string/span[2]').text
            except NoSuchElementException:
                coment_count = 'None'
            post_url = driver.current_url
            driver.close()
            driver.switch_to.window(driver.window_handles[0])

            rtn.append([log_index+1, update_date, title, content, view_count, coment_count, post_url])

            main_window.log_tableview.setRowCount(len(rtn))
            for j in range(7):
                main_window.log_tableview.setItem(log_index, j, QTableWidgetItem(str(rtn[log_index][j])))
            log_index += 1
            init_count += 1

            _custom_sleep(1, 2)
            if log_index % 4 == 0:
                driver.find_element(By.TAG_NAME, 'body').send_keys(Keys.PAGE_DOWN)
                _custom_sleep(3,4)
        
        last += i + 1
        if log_index // 30 >= 1:
            main_window._set_log_message("메모리 초기화를 위해서 20초정도 재정비합니다.", "blue")
            # 메모리 초기화
            driver.close()
            driver.quit()
            _custom_sleep(15,15)
            driver = _drvier_init()
            driver.get(url+ "/videos")
            _custom_sleep(3,4)
            scr = int(init_count / 4)
            for _ in range(scr):
                driver.find_element(By.TAG_NAME, 'body').send_keys(Keys.PAGE_DOWN)
                _custom_sleep(1,2)
            _custom_sleep()

