import time
import requests

from datetime import datetime

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from PySide6.QtWidgets import QApplication, QMainWindow
from PySide6.QtCore import QDate, QRunnable, QThreadPool, QObject, Signal

def _set_total_months_difference(date_string):
    input_date = datetime.strptime(date_string, '%Y-%m-%d')
    current_date = datetime.now()
    years_difference = current_date.year - input_date.year
    months_difference = current_date.month - input_date.month

    # 연도 차이를 월로 변환하고 월 차이를 더함
    total_months_difference = years_difference * 12 + months_difference
    return total_months_difference

def main_search(main_window : QMainWindow):
    date_string = main_window.date_input.date().toString('yyyy-MM-dd')

    options = webdriver.ChromeOptions() 
    options.add_experimental_option("excludeSwitches", ["enable-logging"])
    total_months_difference = _set_total_months_difference(date_string)
    driver = webdriver.Chrome(options=options)
    driver.maximize_window()
    
    if main_window.word_Radiobtn.isChecked():
        driver.get(main_window.current_url + "&s_type=search_subject_memo&s_keyword=.25")
        driver.implicitly_wait(5)
        main_window.log_browser.append('검색어로 검색합니다.')
        word_search(driver, total_months_difference,date_string, main_window.log_browser)

    elif main_window.comment_Radiobtn.isChecked():
        driver.get(main_window.current_url + "&s_type=search_comment&s_keyword=.25")
        driver.implicitly_wait(5)
        main_window.log_browser.append('댓글로 검색합니다.')
        comment_search(driver, total_months_difference,date_string, main_window.log_browser)

    else:
        main_window.log_browser.append('검색어를 선택해주세요.')
    
    return

def _set_date(driver:webdriver.Chrome, total_months_difference:int, date, log):
    driver.find_element(By.XPATH, '//*[@id="container"]/section[1]/article[2]/div[5]/div[2]/button').click()
    driver.find_element(By.XPATH, '//*[@id="calendarInput"]').click()
    
    for _ in range(total_months_difference):
        print('월 이동')
        driver.find_element(By.XPATH, '//*[@id="container"]/section[1]/article[2]/div[5]/div[3]/div/div[2]/div[2]/div/div/div/div[1]/button').click()
        time.sleep(1)

    time.sleep(3)
    # 날짜로 이동
    element = WebDriverWait(driver, 10).until(EC.element_to_be_clickable((By.XPATH, f"//td[@data-day='{date}']")))
    element.click()
    time.sleep(3)

    driver.find_element(By.XPATH, '//*[@id="container"]/section[1]/article[2]/div[5]/div[3]/div/div[2]/div[2]/button').click()
    #TODO : 여기서 빨간글씨가 뜬다면 날짜가 없는것이므로 다시 검색해야함
    time.sleep(3)
    is_page = driver.find_elements(By.XPATH, '//*[@id="container"]/section[1]/article[2]/div[5]/div[3]/div/div[2]/div[3]')
    if is_page:
        log.append("The element exists.")
        pass
    else:
        log.append("The element does not exist.")
        return

def word_search(driver:webdriver.Chrome, total_months_difference:int, date, log):
    class BreakIt(Exception): pass
    _set_date(driver, total_months_difference, date, log)
    
    try:
        page = 1
        base_url = driver.current_url
        focus_date = datetime.strptime(date, '%Y-%m-%d')
        while True:
            is_move_page = driver.current_url
            driver.get(base_url + f"&page={page}")
            driver.implicitly_wait(5)

            # 최대페이지를 넘어가면 1만개 더 로드하는로직
            if is_move_page == driver.current_url:
                driver.find_element(By.CLASS_NAME, 'search_next').click()
                page = 1
                driver.implicitly_wait(5)
                continue
            # 시간측정
            start_time = time.time()
            elements = driver.find_elements(By.XPATH, '//*[@id="container"]/section[1]/article[2]/div[3]/table/tbody')
            for element in elements:
                posts = element.find_elements(By.CLASS_NAME, 'ub-content.us-post')
                for post in posts:
                    title = post.find_element(By.CLASS_NAME, 'gall_tit.ub-word').text
                    writer = post.find_element(By.CLASS_NAME, 'gall_writer.ub-writer').text
                    write_time = post.find_element(By.CLASS_NAME, 'gall_date').get_attribute("title")

                    # 시간을 제외하고 년-월-일만 남김
                    datetime_object = datetime.strptime(write_time, '%Y-%m-%d %H:%M:%S')
                    date_only = datetime_object.date()
                    if date_only != focus_date.date():
                        log.append("검색이 완료 되었습니다.")
                        raise BreakIt
                    log.append(title + writer + write_time)
            end_time = time.time()
            print(end_time-start_time)
            page += 1
            driver.implicitly_wait(5)
    except BreakIt:
        pass

def comment_search(driver:webdriver.Chrome, total_months_difference:int, date, log):
    class BreakIt(Exception): pass
    _set_date(driver, total_months_difference, date, log)
    
    try:
        page = 1
        base_url = driver.current_url
        focus_date = datetime.strptime(date, '%Y-%m-%d')
        while True:
            is_move_page = driver.current_url
            driver.get(base_url + f"&page={page}")
            driver.implicitly_wait(5)

            # 최대페이지를 넘어가면 1만개 더 로드하는로직
            if is_move_page == driver.current_url:
                driver.find_element(By.CLASS_NAME, 'search_next').click()
                page = 1
                driver.implicitly_wait(5)
                continue
            
            elements = driver.find_elements(By.XPATH, '//*[@id="container"]/section[1]/article[2]/div[3]/table/tbody')
            for element in elements:
                posts = element.find_elements(By.CLASS_NAME, 'ub-content.us-post')
                comments = element.find_elements(By.CLASS_NAME, 'search.search_comment')
                for post, comment in zip(posts, comments):
                    post_num = post.find_element(By.CLASS_NAME, 'gall_num').text
                    comment_comtent = comment.find_element(By.CLASS_NAME, 'sch_cmt').text
                    comment_writer = comment.find_element(By.XPATH, 'td[2]').text
                    write_time = post.find_element(By.CLASS_NAME, 'gall_date').get_attribute("title")

                    # 시간을 제외하고 년-월-일만 남김
                    datetime_object = datetime.strptime(write_time, '%Y-%m-%d %H:%M:%S')
                    date_only = datetime_object.date()
                    if date_only != focus_date.date():
                        raise BreakIt
                    log.append(post_num + comment_comtent + comment_writer + write_time)
            page += 1
            driver.implicitly_wait(5)
    except BreakIt:
        pass
    pass        