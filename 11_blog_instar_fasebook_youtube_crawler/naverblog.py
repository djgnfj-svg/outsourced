from selenium.webdriver.common.by import By
from selenium.common.exceptions import NoSuchElementException
from selenium import webdriver
from PySide6.QtWidgets import QTableWidgetItem

from util import _custom_sleep

from datetime import datetime, timedelta
import re
import os
import sys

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

def convert_to_year(input_date):
    current_time = datetime.now()
    hours_ago_match = re.search(r'(\d+)시간전', input_date)
    
    if hours_ago_match:
        hours_ago = int(hours_ago_match.group(1))
        corrected_date = current_time - timedelta(hours=hours_ago)
    else:
        try:
            corrected_date = datetime.strptime(input_date, '%Y. %m. %d. %H:%M')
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

def subtract_hours_from_current_date_only(input_value):
    current_time = datetime.now()
    # "X시간 전" 형식의 입력 처리
    hours_ago_match = re.search(r'(\d+)시간 전', input_value)
    
    if hours_ago_match:
        hours = int(hours_ago_match.group(1))
        corrected_date = current_time - timedelta(hours=hours)
    else:
        # "YYYY. MM. DD. HH:MM" 형식의 입력 처리
        try:
            corrected_date = datetime.strptime(input_value, '%Y. %m. %d. %H:%M')
        except ValueError:
            # 입력 형식이 올바르지 않은 경우
            return "입력 형식이 올바르지 않습니다."

    return corrected_date.strftime('%Y. %m. %d.')

#TODO : N분전 도 있기는 한데... 일단 보류
def naver_blog(driver, main_window, url):
    # url에서 블로그 ID 가져오기
    id = url.split("/")[-1]
    driver.get(f"https://blog.naver.com/PostList.naver?blogId={id}")    
    _custom_sleep()

    is_open = driver.find_element(By.ID, 'toplistSpanBlind').text # <- 가끔 열린상태로 열릴때가 있음 그거에 대한 예외처리 필요
    if is_open == "목록열기":
        driver.find_element(By.ID, 'toplistSpanBlind').click()
    else:
        pass
    temp = driver.find_element(By.CLASS_NAME, 'wrap_ctrl._listbtn')
    temp.find_element(By.CLASS_NAME, 'aline').click()
    _custom_sleep(1,2)
    temp.find_element(By.XPATH, "//*[@data-value='30']").click()
    _custom_sleep(2,3)

    
    rtn = []
    page = 1
    log_index = 0
    while True:
        blog_list = driver.find_element(By.CLASS_NAME, 'blog2_list.blog2_categorylist').find_elements(By.XPATH, 'tbody/tr')
        for blog in blog_list:
            post_url = blog.find_element(By.XPATH, 'td[1]/div/span/a').get_attribute('href')
            driver.execute_script(f"window.open('{post_url}');")
            driver.switch_to.window(driver.window_handles[1])

            _custom_sleep()
            upload_date = driver.find_element(By.CLASS_NAME, 'se_publishDate.pcol2').text
            if compare_year(upload_date, int(main_window.year_combo.currentText())) == 2:
                driver.close()
                driver.switch_to.window(driver.window_handles[0])
                _custom_sleep()
                return rtn
            elif compare_year(upload_date, int(main_window.year_combo.currentText())) == 3:
                driver.close()
                driver.switch_to.window(driver.window_handles[0])
                _custom_sleep()
                continue
            try:
                title = driver.find_element(By.CLASS_NAME, 'se-module.se-module-text.se-title-text').text
            except NoSuchElementException:
                title = driver.find_element(By.CLASS_NAME, 'se_editView.se_title').text
            try:
                content = driver.find_element(By.CLASS_NAME, 'se-main-container').text
            except NoSuchElementException:
                content = driver.find_element(By.CLASS_NAME, 'se_component_wrap.sect_dsc.__se_component_area').text        
            try :
                comment_count = driver.find_element(By.ID, 'commentCount').text
            except NoSuchElementException:
                comment_count = 'none'
            if comment_count == '':
                comment_count = '0'
            #공감 카운트
            try :
                sympathy_count = driver.find_elements(By.CLASS_NAME, 'u_cnt._count')[3].text
            except :
                sympathy_count = 'none'

            driver.close()
            driver.switch_to.window(driver.window_handles[0])
            upload_date = subtract_hours_from_current_date_only(upload_date)
            rtn.append([log_index+1, upload_date, title, content, sympathy_count, comment_count, post_url])
            
            main_window.log_tableview.setRowCount(len(rtn))
            for j in range(7):
                main_window.log_tableview.setItem(log_index, j, QTableWidgetItem(str(rtn[log_index][j])))
            log_index += 1
        
        if page % 4 == 0:
            main_window._set_log_message("메모리 초기화를 위해서 20초정도 재정비합니다.", "blue")
            # 메모리 초기화
            driver.close()
            driver.quit()
            _custom_sleep(15,15)
            driver = _drvier_init()
            driver.get(f"https://blog.naver.com/PostList.naver?blogId={id}")    
            _custom_sleep()

            is_open = driver.find_element(By.ID, 'toplistSpanBlind').text # <- 가끔 열린상태로 열릴때가 있음 그거에 대한 예외처리 필요
            if is_open == "목록열기":
                driver.find_element(By.ID, 'toplistSpanBlind').click()
            else:
                pass
            temp = driver.find_element(By.CLASS_NAME, 'wrap_ctrl._listbtn')
            temp.find_element(By.CLASS_NAME, 'aline').click()
            _custom_sleep(1,2)
            temp.find_element(By.XPATH, "//*[@data-value='30']").click()
            _custom_sleep(1,2)

            # 페이지 찾아가기
            for p in range(1, page):
                try:
                    next_page = driver.find_element(By.CSS_SELECTOR, f".page.pcol2._goPageTop._param\\({p+1}\\)")
                    next_page.click()
                    _custom_sleep(1,2)
                except NoSuchElementException:
                    next_page = driver.find_element(By.CSS_SELECTOR, f".next.pcol2._goPageTop._param\\({p+1}\\).aggregate_click_delegate")
                    next_page.click()
                    _custom_sleep(1,2)
            
        try:
            next_page = driver.find_element(By.CSS_SELECTOR, f".page.pcol2._goPageTop._param\\({page+1}\\)")
            next_page.click()
            page += 1
            _custom_sleep()
        except NoSuchElementException:
            try :
                next_page = driver.find_element(By.CSS_SELECTOR, f".next.pcol2._goPageTop._param\\({page+1}\\).aggregate_click_delegate")
                next_page.click() 
                page += 1
                _custom_sleep()
            except NoSuchElementException:
                break
    return rtn