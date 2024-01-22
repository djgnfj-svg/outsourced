import time
import requests
from datetime import datetime

from selenium import webdriver
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from bs4 import BeautifulSoup
from selenium.webdriver.support.ui import WebDriverWait
from PySide6.QtWidgets import QApplication, QMainWindow
from UI import Ui_MainWindow
from PySide6.QtCore import QDate

class MainWindow(QMainWindow, Ui_MainWindow):
    def __init__(self, *args, obj=None, **kwargs):
        super(MainWindow, self).__init__(*args, **kwargs)
        self.setupUi(self)

        self.date_input.setDate(QDate.currentDate())
        self.gallery_btn.clicked.connect(self.on_click)
        self.date_btn.clicked.connect(self.search)
        # # 버튼 비활성화
        # self.save_btn.setEnabled(False)
        # self.date_btn.setEnabled(False)
        # self.date_input.setEnabled(False)
        
        # #라디오 버튼 비활성화
        # self.word_Radiobtn.setEnabled(False)
        # self.comment_Radiobtn.setEnabled(False)
        
    def on_click(self):
        if self.gallery_input.text() == '':  # 갤러리 이름이 입력되지 않았을 경우
            self.log_browser.append('갤러리 이름이 입력되지 않았습니다.')
            return
        
        gallery_name = self.gallery_input.text()
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'
        }

        if self.maingallery_Radiobtn.isChecked():
            response = requests.get(f'https://gall.dcinside.com/board/lists/?id={gallery_name}', headers=headers)
            if response.apparent_encoding == 'ascii':
                self.log_browser.append('해당 갤러리는 마이너 갤러리 입니다. 다시검색해 주세요')
                return
        elif self.minorgallery_Radiobtn.isChecked():
            response = requests.get(f'https://gall.dcinside.com/mgallery/board/lists/?id={gallery_name}', headers=headers)
            if response.apparent_encoding == 'ascii':
                self.log_browser.append('해당 갤러리는 메인 갤러리 입니다. 다시검색해 주세요')
                return
        elif self.minigallery_Radiobtn.isChecked():
            response = requests.get(f'https://gall.dcinside.com/mini/board/lists/?id={gallery_name}', headers=headers)

        if response.status_code == 200:
            self.current_url = response.url
            self.log_browser.append('해당 갤러리는 존재합니다.')
            self.date_btn.setEnabled(True)
            self.date_input.setEnabled(True)
            self.word_Radiobtn.setEnabled(True)
            self.comment_Radiobtn.setEnabled(True)
        elif response.status_code == 404:
            self.log_browser.append('해당 갤러리는 존재하지 않습니다.')
    
        return

    def search(self):
        print(self.date_input.date().toString('yyyy-MM-dd'))# 2023-11-07
        date_string = self.date_input.date().toString('yyyy-MM-dd')

        # 문자열을 datetime 객체로 변환
        input_date = datetime.strptime(date_string, '%Y-%m-%d')
        current_date = datetime.now()

        # 두 날짜의 연도와 월을 사용하여 차이를 계산
        years_difference = current_date.year - input_date.year
        months_difference = current_date.month - input_date.month

        # 연도 차이를 월로 변환하고 월 차이를 더함
        total_months_difference = years_difference * 12 + months_difference

        options = webdriver.ChromeOptions() 
        options.add_experimental_option("excludeSwitches", ["enable-logging"])
        driver = webdriver.Chrome(options=options)
        driver.maximize_window()

        if self.word_Radiobtn.isChecked():
            driver.get(self.current_url + "&s_type=search_subject_memo&s_keyword=.25")
            driver.implicitly_wait(5)
            self.log_browser.append('검색어로 검색합니다.')
            self.word_search(driver, total_months_difference)
        elif self.comment_Radiobtn.isChecked():
            driver.get(self.current_url + "&s_type=search_comment&s_keyword=.25")
            driver.implicitly_wait(5)
            self.log_browser.append('댓글로 검색합니다.')
            self.comment_search(driver, total_months_difference)
        else:
            self.log_browser.append('검색어를 선택해주세요.')
        return
        
    def word_search(self, driver:webdriver.Chrome, total_months_difference:int):
        date_string = self.date_input.date().toString('yyyy-MM-dd')
        driver.find_element(By.XPATH, '//*[@id="container"]/section[1]/article[2]/div[5]/div[2]/button').click()
        driver.find_element(By.XPATH, '//*[@id="calendarInput"]').click()
        
        for _ in range(total_months_difference):
            print('월 이동')
            driver.find_element(By.XPATH, '//*[@id="container"]/section[1]/article[2]/div[5]/div[3]/div/div[2]/div[2]/div/div/div/div[1]/button').click()
            time.sleep(1)
        time.sleep(3)
        #  이제 날짜 맞춰야함
        element = WebDriverWait(driver, 10).until(EC.element_to_be_clickable((By.XPATH, f"//td[@data-day='{date_string}']")))
        element.click()

        time.sleep(3)
        driver.find_element(By.XPATH, '//*[@id="container"]/section[1]/article[2]/div[5]/div[3]/div/div[2]/div[2]/button').click()
        #검색결과 없는거 체크
        time.sleep(3)

        is_page = driver.find_elements(By.XPATH, '//*[@id="container"]/section[1]/article[2]/div[5]/div[3]/div/div[2]/div[3]')

        if is_page:
            print("The element exists.")
            pass  # 웹 요소가 존재하므로 pass
        else:
            print("The element does not exist.")
            return
        
        class BreakIt(Exception): pass
        try:
            page = 1
            base_url = driver.current_url
            while True:
                is_move_page = driver.current_url
                driver.get(base_url + f"&page={page}")

                time.sleep(2)
                if is_move_page == driver.current_url:
                    #TODO: 검색이동
                    driver.find_element(By.CLASS_NAME, 'search_next').click()
                    page = 1
                    time.sleep(2)
                    continue
                focus_date = datetime.strptime(date_string, '%Y-%m-%d')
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
                            raise BreakIt
                        print(title, writer, write_time)
                page += 100
                time.sleep(2)
        except BreakIt:
            pass

    def comment_search(self, driver, total_months_difference:int):
        date_string = self.date_input.date().toString('yyyy-MM-dd')
        driver.find_element(By.XPATH, '//*[@id="container"]/section[1]/article[2]/div[5]/div[2]/button').click()
        driver.find_element(By.XPATH, '//*[@id="calendarInput"]').click()
        
        for _ in range(total_months_difference):
            print('월 이동')
            driver.find_element(By.XPATH, '//*[@id="container"]/section[1]/article[2]/div[5]/div[3]/div/div[2]/div[2]/div/div/div/div[1]/button').click()
            time.sleep(1)
        time.sleep(3)
        #  이제 날짜 맞춰야함
        element = WebDriverWait(driver, 10).until(EC.element_to_be_clickable((By.XPATH, f"//td[@data-day='{date_string}']")))
        element.click()

        time.sleep(3)
        driver.find_element(By.XPATH, '//*[@id="container"]/section[1]/article[2]/div[5]/div[3]/div/div[2]/div[2]/button').click()
        #검색결과 없는거 체크
        time.sleep(3)

        is_page = driver.find_elements(By.XPATH, '//*[@id="container"]/section[1]/article[2]/div[5]/div[3]/div/div[2]/div[3]')

        if is_page:
            print("The element exists.")
            pass  # 웹 요소가 존재하므로 pass
        else:
            print("The element does not exist.")
            return
        
        class BreakIt(Exception): pass
        try:
            page = 1
            base_url = driver.current_url
            while True:
                is_move_page = driver.current_url
                driver.get(base_url + f"&page={page}")

                time.sleep(2)
                if is_move_page == driver.current_url:
                    #TODO: 검색이동
                    driver.find_element(By.CLASS_NAME, 'search_next').click()
                    page = 1
                    time.sleep(2)
                    continue
                focus_date = datetime.strptime(date_string, '%Y-%m-%d')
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
                        print(post_num, comment_comtent, comment_writer, write_time)
                page += 100
                time.sleep(2)
        except BreakIt:
            pass
        pass        

if __name__ == '__main__':
    app = QApplication()
    window = MainWindow()
    window.show()
    app.exec()