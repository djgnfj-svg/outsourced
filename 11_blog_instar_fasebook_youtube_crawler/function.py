import time

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.common.exceptions import NoSuchElementException

from PySide6.QtWidgets import QTableWidgetItem
from fasebook import fasebook
from instagram import instagram

from naver_blog import naver_blog
from youtube import youtube


#1.인스타 2.페북 3.블로그 4.유튜브
def _url_validation(url, index):
    if index == 1:
        if url.find("instagram.com") == -1:
            return False
    elif index == 2:
        if url.find("facebook.com") == -1:
            return False
    elif index == 3:
        if url.find("blog.naver.com") == -1:
            return False
    elif index == 4:
        if url.find("youtube.com") == -1:
            return False
    return True

def _drvier_init():
    options = webdriver.ChromeOptions()
    options.add_experimental_option("excludeSwitches", ["enable-logging"])
    # options.add_argument("headless")

    driver = webdriver.Chrome(options=options)
    driver.implicitly_wait(5)
    driver.maximize_window()
    return driver

def serach_main(main_window, target_index, url):
    '''
    1. 타겟 인덱스에 따라 URL 검증
    2  URL 검색
    '''
    # 인덱스 변환
    if _url_validation(url, target_index) == False:
        main_window._set_log_message("URL과 테그가 일치하지 않습니다. 확인후 다시시도해주세요.", "red")
        time.sleep(1)
        return []
    rtn = []
    driver = _drvier_init()
    #1.인스타 2.페북 3.블로그 컷 4.유튜브
    if target_index == 1:
        rtn = instagram(driver, main_window, url)
        pass
    elif target_index == 2:
        rtn = fasebook(driver, main_window, url)
        pass
    elif target_index == 3:
        rtn = naver_blog(driver, main_window, url)
    elif target_index == 4:
        rtn = youtube(driver, main_window, url)
    driver.quit()
    main_window._set_log_message("검색이 완료되었습니다.", "green")
    time.sleep(1)
    return rtn