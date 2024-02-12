from selenium.webdriver.common.by import By
from selenium.common.exceptions import NoSuchElementException
from PySide6.QtWidgets import QTableWidgetItem

from util import _custom_sleep

#TODO : 3시간 2시간 일경우 투데이에서 뺴야함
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
            title = driver.find_element(By.CLASS_NAME, 'se-module.se-module-text.se-title-text').text
            content = driver.find_element(By.CLASS_NAME, 'se-main-container').text
            
            try :
                comment_count = driver.find_element(By.ID, 'commentCount').text
            except NoSuchElementException:
                comment_count = '0'
            #공감 카운트
            try :
                sympathy_count = driver.find_elements(By.CLASS_NAME, 'u_cnt._count')[3].text
            except :
                sympathy_count = '0'

            driver.close()
            driver.switch_to.window(driver.window_handles[0])

            rtn.append([log_index+1, upload_date, title, content, sympathy_count, comment_count, post_url])
            
            main_window.log_tableview.setRowCount(len(rtn))
            for j in range(7):
                main_window.log_tableview.setItem(log_index, j, QTableWidgetItem(str(rtn[log_index][j])))
            log_index += 1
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