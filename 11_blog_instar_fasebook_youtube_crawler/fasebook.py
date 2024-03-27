
from util import _custom_sleep

from selenium.webdriver.common.by import By
from selenium.common.exceptions import NoSuchElementException
from PySide6.QtWidgets import QTableWidgetItem

from datetime import datetime, timedelta
import re

def convert_to_year(input_date):
    current_time = datetime.now()
    # "X시간" 형태 처리
    hours_ago_match = re.search(r'(\d+)시간', input_date)
    
    if hours_ago_match:
        hours_ago = int(hours_ago_match.group(1))
        corrected_date = current_time - timedelta(hours=hours_ago)
    else:
        # "YYYY년 MM월 DD일" 형태 처리
        try:
            corrected_date = datetime.strptime(input_date, '%Y년 %m월 %d일')
        except ValueError:
            # "M월 D일 오전/오후 H:MM" 형태 처리
            try:
                # 현재 년도를 입력 문자열에 추가
                input_date_with_year = f"{current_time.year}년 {input_date}"
                # "오전"과 "오후"를 "AM"과 "PM"으로 변환
                input_date_with_year = input_date_with_year.replace("오전", "AM").replace("오후", "PM")
                corrected_date = datetime.strptime(input_date_with_year, '%Y년 %m월 %d일 %p %I:%M')
            except ValueError:
                # "D일" 형태 처리
                try:
                    # 입력에서 날짜 추출
                    day_match = re.search(r'(\d+)일', input_date)
                    if day_match:
                        day = int(day_match.group(1))
                        # 현재 날짜에서 날짜 빼기
                        corrected_date = current_time - timedelta(days=day)
                    else:
                        return None  # 입력 형식 오류 시 None 반환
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
    
def subtract_from_current_date(input_value):
    current_time = datetime.now()
    # "X시간" 형태 처리
    hours_match = re.search(r'(\d+)시간', input_value)
    date_match = re.search(r'(\d+)월 (\d+)일', input_value)
    days_match = re.search(r'(\d+)일', input_value)
    if hours_match:
        hours = int(hours_match.group(1))
        corrected_date = current_time - timedelta(hours=hours)
    elif date_match:
        month = int(date_match.group(1))
        day = int(date_match.group(2))
        corrected_date = datetime(year=current_time.year, month=month, day=day)
    elif days_match:
        days = int(days_match.group(1))
        corrected_date = current_time - timedelta(days=days)
    else :
        return "입력 형식이 올바르지 않습니다."  # 포맷에 맞지 않으면 오류 메시지 반환

    return corrected_date.strftime('%Y. %m. %d.')
# TODO : 날짜 3일 2일 이면 투데이에서 뺴야함
def fasebook(driver, main_window, url):
    driver.get(url)
    _custom_sleep(3, 5)

    driver.find_element(By.XPATH, '/html/body/div[1]/div/div[1]/div/div[5]/div/div/div[1]/div/div[2]/div/div/div/div[1]/div').click()
    rtn = []
    log_index = 0
    print_index = 0
    while True:
        post = driver.find_element(By.XPATH, f'/html/body/div[1]/div/div[1]/div/div[3]/div/div/div[1]/div[1]/div/div/div[4]/div[2]/div/div[2]/div/div[{log_index+1}]')
        try :
            like_count = post.find_element(By.XPATH, 'div/div/div/div/div/div/div/div/div/div/div[2]/div/div/div[4]/div/div/div[1]/div/div[1]/div/div[1]/span[2]/span/span').text
        except NoSuchElementException:
            like_count = '0'
        try :
            comment_count = post.find_element(By.XPATH, 'div/div/div/div/div/div/div/div/div/div/div[2]/div/div/div[4]/div/div/div[1]/div/div[1]/div/div[2]/div/span/div/div/div[1]/span').text
        except NoSuchElementException:
            comment_count = '0'
        
        try :
            a = post.find_element(By.CSS_SELECTOR, '.x1ey2m1c.x9f619.xds687c.x10l6tqk.x17qophe.x13vifvy.x1ypdohk').get_attribute('role')
            if a == "presentation":
                content_type = '영상'
            else:
                content_type = '사진'
        except NoSuchElementException:
            content_type = '사진'
        updated_date = post.find_element(By.XPATH, 'div/div/div/div/div/div/div/div/div/div/div[2]/div/div/div[2]/div/div[2]/div/div[2]/span/span/span[2]/span/a/span').text
        if compare_year(updated_date, int(main_window.year_combo.currentText())) == 2:
            _custom_sleep()
            return rtn
        elif compare_year(updated_date, int(main_window.year_combo.currentText())) == 3:
            driver.execute_script("arguments[0].scrollIntoView();", post)
            log_index += 1
            _custom_sleep()
            continue

        post_url = post.find_element(By.XPATH, 'div/div/div/div/div/div/div/div/div/div/div[2]/div/div/div[2]/div/div[2]/div/div[2]/span/span/span[2]/span/a').get_attribute('href')
        
        content_area = post.find_element(By.XPATH, 'div/div/div/div/div/div/div/div/div/div/div[2]/div/div/div[3]/div[1]/div')
        driver.execute_script("arguments[0].scrollIntoView();", post)
        driver.execute_script("window.scrollBy(0, -30)")
        _custom_sleep(1, 2)
        
        try:
            a = content_area.find_element(By.CSS_SELECTOR, '.x1i10hfl.xjbqb8w.x1ejq31n.xd10rxx.x1sy0etr.x17r0tee.x972fbf.xcfux6l.x1qhh985.xm0m39n.x9f619.x1ypdohk.xt0psk2.xe8uvvx.xdj266r.x11i5rnm.xat24cr.x1mh8g0r.xexx8yu.x4uap5.x18d9i69.xkhd6sd.x16tdsg8.x1hl2dhg.xggy1nq.x1a2a7pz.xt0b8zv.xzsf02u.x1s688f').text
            if a == "더 보기":
                content_area.find_element(By.CSS_SELECTOR, '.x1i10hfl.xjbqb8w.x1ejq31n.xd10rxx.x1sy0etr.x17r0tee.x972fbf.xcfux6l.x1qhh985.xm0m39n.x9f619.x1ypdohk.xt0psk2.xe8uvvx.xdj266r.x11i5rnm.xat24cr.x1mh8g0r.xexx8yu.x4uap5.x18d9i69.xkhd6sd.x16tdsg8.x1hl2dhg.xggy1nq.x1a2a7pz.xt0b8zv.xzsf02u.x1s688f').click()
            _custom_sleep(1, 2)
        except NoSuchElementException:
            pass

        try :
            content = post.find_element(By.XPATH, 'div/div/div/div/div/div/div/div/div/div/div[2]/div/div/div[3]/div[1]/div/div/div').text
        except NoSuchElementException:
            content = ""
            
        # 이번년인지 여부
        if int(main_window.year_combo.currentText()) == datetime.now().year:
            updated_date = subtract_from_current_date(updated_date)
        else:
            updated_date = updated_date.replace('년 ', '.').replace('월 ', '.').replace('일', '')
        
        rtn.append([print_index+1, updated_date, content_type, content, like_count, comment_count, post_url])
        main_window.log_tableview.setRowCount(len(rtn))
        for j in range(7):
            main_window.log_tableview.setItem(print_index, j, QTableWidgetItem(str(rtn[print_index][j])))
        log_index += 1
        print_index += 1