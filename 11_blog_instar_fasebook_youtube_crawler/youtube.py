import re

from util import _custom_sleep

from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.common.exceptions import NoSuchElementException
from PySide6.QtWidgets import QTableWidgetItem

def youtube(driver, main_window, url):
    rtn = []
    driver.get(url+ "/videos")
    _custom_sleep()

    log_index = 0
    last = 0
    is_mute = False
    while True:
        video_list = driver.find_elements(By.XPATH, '//*[@id="contents"]/ytd-rich-item-renderer')[last:]
        if len(video_list) == 0:
            break
        for i, video in enumerate(video_list):
            title = video.find_element(By.ID, "video-title-link").text
            link = video.find_element(By.ID, "video-title-link").get_attribute('href')
            driver.execute_script(f"window.open('{link}&autoplay=0');")
            driver.switch_to.window(driver.window_handles[1])
            _custom_sleep(3,4)
            if not is_mute:
                driver.find_element(By.TAG_NAME, 'body').send_keys("m")
                _custom_sleep(0.5, 0.8)
                is_mute = True
            
            driver.find_element(By.XPATH, '//*[@id="expand"]').click()
            _custom_sleep(0.5, 0.8)
            # 조회수
            _view_count = driver.find_element(By.XPATH, '//*[@id="info"]/span[1]').text
            view_count = re.sub(r'[^0-9,]', '', _view_count)
            date = driver.find_element(By.XPATH, '//*[@id="info"]/span[3]').text
            try :
                content = driver.find_element(By.XPATH, '//*[@id="description-inline-expander"]/yt-attributed-string').text
            except NoSuchElementException:
                content = ""
            # 키보드 입력하기 페이지 다운
            for _ in range(2):
                driver.find_element(By.TAG_NAME, 'body').send_keys(Keys.PAGE_DOWN)
                _custom_sleep(0.5, 0.8)

            coment_count = driver.find_element(By.XPATH, '//*[@id="count"]/yt-formatted-string/span[2]').text
            url = driver.current_url
            driver.close()
            driver.switch_to.window(driver.window_handles[0])

            rtn.append([log_index, date, title, content, view_count, coment_count, url])

            main_window.log_tableview.setRowCount(len(rtn))
            for j in range(7):
                main_window.log_tableview.setItem(log_index, j, QTableWidgetItem(str(rtn[log_index][j])))
            log_index += 1

            _custom_sleep(1, 2)
            if log_index % 8 == 0:
                driver.find_element(By.TAG_NAME, 'body').send_keys(Keys.PAGE_DOWN)
                _custom_sleep()
        last += i + 1
    return rtn
