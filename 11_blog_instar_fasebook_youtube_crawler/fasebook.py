
from util import _custom_sleep

from selenium.webdriver.common.by import By
from selenium.common.exceptions import NoSuchElementException
from PySide6.QtWidgets import QTableWidgetItem


# TODO : 날짜 3일 2일 이면 투데이에서 뺴야함
def fasebook(driver, main_window, url):
    driver.get(url)
    _custom_sleep(3, 5)

    driver.find_element(By.XPATH, '/html/body/div[1]/div/div[1]/div/div[5]/div/div/div[1]/div/div[2]/div/div/div/div[1]/div').click()
    rtn = []
    log_index = 0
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
        post_url = post.find_element(By.XPATH, 'div/div/div/div/div/div/div/div/div/div/div[2]/div/div/div[2]/div/div[2]/div/div[2]/span/span/span[2]/span/a').get_attribute('href')
        
        content_area = post.find_element(By.XPATH, 'div/div/div/div/div/div/div/div/div/div/div[2]/div/div/div[3]/div[1]/div')
        driver.execute_script("arguments[0].scrollIntoView();", post)
        driver.execute_script("window.scrollBy(0, -30)")
        
        _custom_sleep(2, 4)
        try:
            a = content_area.find_element(By.CSS_SELECTOR, '.x1i10hfl.xjbqb8w.x1ejq31n.xd10rxx.x1sy0etr.x17r0tee.x972fbf.xcfux6l.x1qhh985.xm0m39n.x9f619.x1ypdohk.xt0psk2.xe8uvvx.xdj266r.x11i5rnm.xat24cr.x1mh8g0r.xexx8yu.x4uap5.x18d9i69.xkhd6sd.x16tdsg8.x1hl2dhg.xggy1nq.x1a2a7pz.xt0b8zv.xzsf02u.x1s688f').text
            if a == "더 보기":
                content_area.find_element(By.CSS_SELECTOR, '.x1i10hfl.xjbqb8w.x1ejq31n.xd10rxx.x1sy0etr.x17r0tee.x972fbf.xcfux6l.x1qhh985.xm0m39n.x9f619.x1ypdohk.xt0psk2.xe8uvvx.xdj266r.x11i5rnm.xat24cr.x1mh8g0r.xexx8yu.x4uap5.x18d9i69.xkhd6sd.x16tdsg8.x1hl2dhg.xggy1nq.x1a2a7pz.xt0b8zv.xzsf02u.x1s688f').click()
        except NoSuchElementException:
            pass
        _custom_sleep(1, 3)
        try :
            content = post.find_element(By.XPATH, 'div/div/div/div/div/div/div/div/div/div/div[2]/div/div/div[3]/div[1]/div/div/div').text
        except NoSuchElementException:
            content = ""
        rtn.append([log_index+1, updated_date, content_type, content, like_count, comment_count, post_url])
        main_window.log_tableview.setRowCount(len(rtn))
        for j in range(7):
            main_window.log_tableview.setItem(log_index, j, QTableWidgetItem(str(rtn[log_index][j])))
        
        if log_index > 3:
            break
        log_index += 1
    return rtn