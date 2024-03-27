import random
import time
import requests
import csv
from datetime import datetime
from typing import Callable

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from PySide6.QtWidgets import QApplication, QMainWindow, QTableWidgetItem
from PySide6.QtCore import QDate, QRunnable, QThreadPool, QObject, Signal

def custom_sleep(min=2, max=3):
    time.sleep(random.uniform(min, max))
   
def _set_total_months_difference(date_string):
    input_date = datetime.strptime(date_string, '%Y-%m-%d')
    current_date = datetime.now()
    years_difference = current_date.year - input_date.year
    months_difference = current_date.month - input_date.month

    # 연도 차이를 월로 변환하고 월 차이를 더함
    total_months_difference = years_difference * 12 + months_difference
    return total_months_difference

def _set_date(driver:webdriver.Chrome, total_months_difference:int, date, log_func):
    driver.find_element(By.XPATH, '//*[@id="container"]/section[1]/article[2]/div[5]/div[2]/button').click()
    driver.find_element(By.XPATH, '//*[@id="calendarInput"]').click()
    
    # 월단위 이동
    for _ in range(total_months_difference):
        driver.find_element(By.XPATH, '//*[@id="container"]/section[1]/article[2]/div[5]/div[3]/div/div[2]/div[2]/div/div/div/div[1]/button').click()
        time.sleep(1)

    time.sleep(3)
    # 날짜로 이동
    element = WebDriverWait(driver, 10).until(EC.element_to_be_clickable((By.XPATH, f"//td[@data-day='{date}']")))
    element.click()
    custom_sleep()

    driver.find_element(By.XPATH, '//*[@id="container"]/section[1]/article[2]/div[5]/div[3]/div/div[2]/div[2]/button').click()
    custom_sleep()

def _is_content(driver:webdriver.Chrome, log_func):
    element = WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.CLASS_NAME, 'hint_txt.font_red')))
    # element의 스타일이 display: none; 이면 글이 없는것
    if element.get_attribute("style") == 'display: none;':
        return True
    else :
        return False

def main_search(main_window : QMainWindow, log_func:Callable, view_table):
    date_string = main_window.date_input.date().toString('yyyy-MM-dd')
    total_months_difference = _set_total_months_difference(date_string)

    user_agent = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/121.0.0.0 Safari/537.36"

    # 크롬 옵션 인스턴스 생성
    options = webdriver.ChromeOptions()
    options.add_argument(f'user-agent={user_agent}')
    options.add_experimental_option('excludeSwitches', ['enable-logging'])
    # 크롬 드라이버에 옵션 적용
    driver = webdriver.Chrome(options=options)
    driver.maximize_window()
    driver.implicitly_wait(5)

    result = []    
    if main_window.word_Radiobtn.isChecked():
        driver.get(main_window.current_url + "&s_type=search_subject_memo&s_keyword=.25")
        driver.implicitly_wait(5)
        log_func('검색어로 검색합니다.', 'blue')
        result = word_search(driver, total_months_difference, date_string, log_func, view_table)

    elif main_window.comment_Radiobtn.isChecked():
        driver.get(main_window.current_url + "&s_type=search_comment&s_keyword=.25")
        driver.implicitly_wait(5)
        log_func('댓글로 검색합니다.', 'blue')
        result = comment_search(driver, total_months_difference, date_string, log_func, view_table)

    else:
        log_func('검색어를 선택해주세요.', 'red')
    driver.quit()
    return result

def word_search(driver:webdriver.Chrome, total_months_difference:int, date, log_func, view_table):
    class BreakIt(Exception): pass

    _set_date(driver, total_months_difference, date, log_func)
    is_content = _is_content(driver, log_func)
    if not is_content:
        return []

    result = []
    page = 1
    base_url = driver.current_url
    focus_date = datetime.strptime(date, '%Y-%m-%d')
    try:
        while True:
            is_move_page = driver.current_url
            driver.get(base_url + f"&page={page}")
            custom_sleep(2,4)
            driver.implicitly_wait(5)

            # 최대페이지를 넘어가면 1만개 더 로드하는로직
            if is_move_page == driver.current_url:
                driver.find_element(By.CLASS_NAME, 'search_next').click()
                page = 1
                base_url = driver.current_url
                driver.implicitly_wait(5)
                continue

            elements = driver.find_elements(By.XPATH, '//*[@id="container"]/section[1]/article[2]/div[3]/table/tbody')
            for element in elements:
                posts = element.find_elements(By.CLASS_NAME, 'ub-content.us-post')
                for post in posts:
                    title = post.find_element(By.CLASS_NAME, 'gall_tit.ub-word').text
                    commenter = post.find_element(By.CLASS_NAME, 'gall_writer.ub-writer').text
                    write_time = post.find_element(By.CLASS_NAME, 'gall_date').get_attribute("title")

                    if "(" in commenter and ")" in commenter:
                        writer_name, rest = commenter.rsplit("(", 1)
                        writer_name = writer_name.strip()
                        writer_ip = rest.replace(")", "").strip()
                    else:
                        writer_name = commenter
                        writer_ip = "IP없음"

                    # 시간을 제외하고 년-월-일만 남김
                    datetime_object = datetime.strptime(write_time, '%Y-%m-%d %H:%M:%S')
                    date_only = datetime_object.date()
                    if date_only != focus_date.date():
                        raise BreakIt
                    
                    # 새 행을 추가
                    row_position = view_table.rowCount()
                    view_table.insertRow(row_position)

                    # 각 열에 항목을 추가
                    view_table.setItem(row_position, 0, QTableWidgetItem(title))
                    view_table.setItem(row_position, 1, QTableWidgetItem(writer_name))
                    view_table.setItem(row_position, 2, QTableWidgetItem(writer_ip))
                    view_table.setItem(row_position, 3, QTableWidgetItem(write_time))
                    result.append([title,writer_name, writer_ip,write_time])
            page += 1
            log_func(f'현재 {len(result)}개를 크롤링 했습니다.', 'blue')
    except BreakIt:
        pass
    return result

def comment_search(driver:webdriver.Chrome, total_months_difference:int, date, log_func, view_table):
    class BreakIt(Exception): pass
    _set_date(driver, total_months_difference, date, log_func)
    is_content = _is_content(driver, log_func)
    if not is_content:
        return []

    result = []
    page = 1
    base_url = driver.current_url
    focus_date = datetime.strptime(date, '%Y-%m-%d')
    try:
        while True:
            is_move_page = driver.current_url
            driver.get(base_url + f"&page={page}")
            custom_sleep(2,4)

            # 최대페이지를 넘어가면 1만개 더 로드하는로직
            if is_move_page == driver.current_url:
                driver.find_element(By.CLASS_NAME, 'search_next').click()
                page = 1
                base_url = driver.current_url
                continue
            
            wait = WebDriverWait(driver, 10)  # 10초 동안 대기
            elements = wait.until(EC.presence_of_all_elements_located((By.XPATH, '//*[@id="container"]/section[1]/article[2]/div[3]/table/tbody')))

            for element in elements:
                posts = element.find_elements(By.CLASS_NAME, 'ub-content.us-post')
                comments = element.find_elements(By.CLASS_NAME, 'search.search_comment')
                for post, comment in zip(posts, comments):
                    post_num = post.find_element(By.CLASS_NAME, 'gall_num').text
                    comment_comtent = comment.find_element(By.CLASS_NAME, 'sch_cmt').text
                    commenter = comment.find_element(By.XPATH, 'td[2]').text
                    write_time = post.find_element(By.CLASS_NAME, 'gall_date').get_attribute("title")

                    if "(" in commenter and ")" in commenter:
                        writer_name, rest = commenter.rsplit("(", 1)
                        writer_name = writer_name.strip()
                        writer_ip = rest.replace(")", "").strip()
                    else:
                        writer_name = commenter
                        writer_ip = "IP없음"
                    


                    #comment_time 다른값들과 다르게 01.17 이렇게 되어있다 그러니 비교를위해 변경해야한다.
                    # 시간을 제외하고 년-월-일만 남김
                    comment_time = comment.find_element(By.CLASS_NAME, 'gall_date').text
                    if len(comment_time.split('.')) == 2:
                        comment_time = f'{datetime.now().year}.{comment_time}'
                    elif len(comment_time.split('.')) == 3:
                        comment_time = '20' + comment_time
                    comment_time = comment_time.replace('.', '-') # 년도가 다르면 그냥 년도를 줌 ㅇㅇ
                    # 00:00:00 더하기
                    comment_time += ' 00:00:00'
                    

                    datetime_object = datetime.strptime(comment_time, '%Y-%m-%d %H:%M:%S')
                    date_only = datetime_object.date()
                    if date_only != focus_date.date():
                        raise BreakIt
                    
                    # 새 행을 추가
                    row_position = view_table.rowCount()
                    view_table.insertRow(row_position)

                    # 각 열에 항목을 추가
                    view_table.setItem(row_position, 0, QTableWidgetItem(post_num))
                    view_table.setItem(row_position, 1, QTableWidgetItem(comment_comtent))
                    view_table.setItem(row_position, 2, QTableWidgetItem(writer_name))
                    view_table.setItem(row_position, 3, QTableWidgetItem(writer_ip))
                    view_table.setItem(row_position, 4, QTableWidgetItem(write_time))
                    result.append([post_num, comment_comtent, writer_name,writer_ip, write_time])
            page += 1
            log_func(f'현재 {int(len(result))}개를 크롤링 했습니다.', 'blue')
    except BreakIt:
        pass
    except Exception as e:
        log_func(f'에러가 발생했습니다. {e}', 'red')
    return result

def csv_save(result: list, log, column_num):
    file_name = 'result.csv'
    if column_num == 5:
        headers = ['POST 번호', '댓글내용', '댓글 작성자','댓글 작성자IP', 'POST 작성시간']
    elif column_num == 4:
        headers = ['내용', '작성자ID', '작성자IP', '작성일']

    with open(file_name, 'w', newline='', encoding='utf-8') as file:
        writer = csv.writer(file)
        writer.writerow(headers)  # 헤더를 작성합니다.
        writer.writerows(result)
    