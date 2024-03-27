
from util import _custom_sleep

from selenium.webdriver.common.by import By
from selenium.common.exceptions import NoSuchElementException
from selenium.webdriver.common.keys import Keys
from selenium.webdriver import ActionChains

from PySide6.QtWidgets import QTableWidgetItem


from datetime import datetime


def convert_to_year(input_date):
    try:
        # 입력된 날짜가 "YYYY년 MM월 DD일" 형태인 경우, 해당 날짜를 datetime 객체로 변환
        corrected_date = datetime.strptime(input_date, '%Y년 %m월 %d일')
        return corrected_date.year
    except ValueError:
        # 입력 형식 오류 시 None 반환
        return None

def compare_year(input_date, target_year):
    input_year = convert_to_year(input_date)
    
    if input_year is None:
        return "입력 형식이 올바르지 않습니다."
    
    # 입력받은 데이터의 년도가 target_year와의 비교 결과 반환
    if input_year == target_year:
        return 1  # 같음
    elif input_year < target_year:
        return 2  # 작음
    else:
        return 3  # 큼
def driver_login(driver, main_window):
    _custom_sleep(4, 5)

    main_window._set_log_message("로그인은 40초 정도 소요됩니다.", "green")
    driver.find_element(By.NAME, "username").send_keys(main_window.instar_id.text())
    _custom_sleep(4, 5)
    driver.find_element(By.NAME, "password").send_keys(main_window.instar_pw.text())
    _custom_sleep(4, 5)
    driver.find_element(By.XPATH, '//*[@id="loginForm"]/div/div[3]').click()
    try:
        a = driver.find_element(By.XPATH, '//*[@id="loginForm"]/span/div')
        main_window._set_log_message("instar 로그인이 실패했습니다. 30초안에 수동 로그인 못하시면 프로그램이 정지됩니다.", "red")
    except NoSuchElementException:
        pass
    _custom_sleep(30, 40)

def instagram(driver, main_window, url):
    driver.get("https://www.instagram.com/accounts/login/")
    driver_login(driver, main_window)
    main_window._set_log_message("로그인이 완료되었습니다. 크롤링을 시작합니다.", "green")
    driver.get(url)
    _custom_sleep(5, 8)

    count = 0
    log_index = 0
    rtn = []
    last = 0
    old_list = []
    # 게시믈 리스트 만들기
    while True:
        posts_list = driver.find_elements(By.CSS_SELECTOR, '._ac7v.xzboxd6.xras4av.xgc1b0m')
       
        filtered_posts_list = []
        for post in posts_list:
            if post not in old_list:
                filtered_posts_list.append(post)
        old_list.extend(filtered_posts_list)

        row_count = 0
        for row_post in filtered_posts_list:
            driver.execute_script("arguments[0].scrollIntoView();", row_post)
                
            _custom_sleep(1, 2)
            posts = row_post.find_elements(By.XPATH, './div')
            row_count += 1
            for post in posts:
                actions = ActionChains(driver)
                actions.move_to_element(post).perform()                
                # 댓글 수
                try:
                    comment_count = post.find_element(By.XPATH, ' a/div[3]/ul/li[2]/span[1]/span').text
                except NoSuchElementException:
                    comment_count = "비공개"
                # post로 이동
                post.click()
                _custom_sleep(2, 3)

                upload_date = driver.find_element(By.CLASS_NAME, 'x1p4m5qa').get_attribute('title')
                if compare_year(upload_date, int(main_window.year_combo.currentText())) == 2:
                    return rtn
                elif compare_year(upload_date, int(main_window.year_combo.currentText())) == 3:
                    driver.find_element(By.CSS_SELECTOR, 'body > div.x1n2onr6.xzkaem6 > div.x9f619.x1n2onr6.x1ja2u2z > div > div.x160vmok.x10l6tqk.x1eu8d0j.x1vjfegm > div').click()
                    _custom_sleep(1, 2)
                    continue
                try :
                    temp = driver.find_element(By.CSS_SELECTOR, 'body > div.x1n2onr6.xzkaem6 > div.x9f619.x1n2onr6.x1ja2u2z > div > div.x1uvtmcs.x4k7w5x.x1h91t0o.x1beo9mf.xaigb6o.x12ejxvf.x3igimt.xarpa2k.xedcshv.x1lytzrv.x1t2pt76.x7ja8zs.x1n2onr6.x1qrby5j.x1jfb8zj > div > div > div > div > div.xb88tzc.xw2csxc.x1odjw0f.x5fp0pe.x1qjc9v5.xjbqb8w.x1lcm9me.x1yr5g0i.xrt01vj.x10y3i5r.xr1yuqi.xkrivgy.x4ii5y1.x1gryazu.x15h9jz8.x47corl.xh8yej3.xir0mxb.x1juhsu6 > div > article > div > div._aatk._aatl._aatm > div > div._aamn > div.x9f619.xjbqb8w.x78zum5.x168nmei.x13lgxp2.x5pf9jr.xo71vjh.x10l6tqk.x1ey2m1c.x13vifvy.x17qophe.xds687c.x1plvlek.xryxfnj.x1c4vz4f.x2lah0s.xdt5ytf.xqjyukv.x1qjc9v5.x1oa3qoh.x1nhvcw1 > div > div > div > ul > li:nth-child(2) > div > div > div > div > div._aagw')
                    content_type = "사진"
                except NoSuchElementException:
                    try : 
                        temp = driver.find_element(By.CSS_SELECTOR, 'body > div.x1n2onr6.xzkaem6 > div.x9f619.x1n2onr6.x1ja2u2z > div > div.x1uvtmcs.x4k7w5x.x1h91t0o.x1beo9mf.xaigb6o.x12ejxvf.x3igimt.xarpa2k.xedcshv.x1lytzrv.x1t2pt76.x7ja8zs.x1n2onr6.x1qrby5j.x1jfb8zj > div > div > div > div > div.xb88tzc.xw2csxc.x1odjw0f.x5fp0pe.x1qjc9v5.xjbqb8w.x1lcm9me.x1yr5g0i.xrt01vj.x10y3i5r.xr1yuqi.xkrivgy.x4ii5y1.x1gryazu.x15h9jz8.x47corl.xh8yej3.xir0mxb.x1juhsu6 > div > article > div > div._aatk._aatl._aatm > div > div._aamn > div.x9f619.xjbqb8w.x78zum5.x168nmei.x13lgxp2.x5pf9jr.xo71vjh.x10l6tqk.x1ey2m1c.x13vifvy.x17qophe.xds687c.x1plvlek.xryxfnj.x1c4vz4f.x2lah0s.xdt5ytf.xqjyukv.x1qjc9v5.x1oa3qoh.x1nhvcw1 > div > div > div > ul > li:nth-child(2) > div > div > div > div > div > div > div > div > div > div > div.x9f619.xjbqb8w.x78zum5.x168nmei.x13lgxp2.x5pf9jr.xo71vjh.x10l6tqk.x1ey2m1c.xds687c.x1plvlek.xryxfnj.x1c4vz4f.x2lah0s.xdt5ytf.xqjyukv.x1qjc9v5.x1oa3qoh.x1nhvcw1 > button')
                        content_type = "영상"
                    except NoSuchElementException:
                        try :
                            temp = driver.find_element(By.CSS_SELECTOR, 'body > div.x1n2onr6.xzkaem6 > div.x9f619.x1n2onr6.x1ja2u2z > div > div.x1uvtmcs.x4k7w5x.x1h91t0o.x1beo9mf.xaigb6o.x12ejxvf.x3igimt.xarpa2k.xedcshv.x1lytzrv.x1t2pt76.x7ja8zs.x1n2onr6.x1qrby5j.x1jfb8zj > div > div > div > div > div.xb88tzc.xw2csxc.x1odjw0f.x5fp0pe.x1qjc9v5.xjbqb8w.x1lcm9me.x1yr5g0i.xrt01vj.x10y3i5r.xr1yuqi.xkrivgy.x4ii5y1.x1gryazu.x15h9jz8.x47corl.xh8yej3.xir0mxb.x1juhsu6 > div > article > div > div._aatk._aatl > div > div > div > div > div > div > div > div > div > div.x9f619.xjbqb8w.x78zum5.x168nmei.x13lgxp2.x5pf9jr.xo71vjh.x10l6tqk.x1ey2m1c.xds687c.x1plvlek.xryxfnj.x1c4vz4f.x2lah0s.xdt5ytf.xqjyukv.x1qjc9v5.x1oa3qoh.x1nhvcw1 > button > div')
                            content_type = "영상"
                        except NoSuchElementException:
                            content_type = "사진"
                        
                try :
                    content = driver.find_element(By.CSS_SELECTOR, '._a9zj._a9zl._a9z5').find_element(By.CLASS_NAME, '_a9zr').text
                except NoSuchElementException:
                    content = "글없음"
                
                try :
                    likes = driver.find_element(By.CSS_SELECTOR, 'body > div.x1n2onr6.xzkaem6 > div.x9f619.x1n2onr6.x1ja2u2z > div > div.x1uvtmcs.x4k7w5x.x1h91t0o.x1beo9mf.xaigb6o.x12ejxvf.x3igimt.xarpa2k.xedcshv.x1lytzrv.x1t2pt76.x7ja8zs.x1n2onr6.x1qrby5j.x1jfb8zj > div > div > div > div > div.xb88tzc.xw2csxc.x1odjw0f.x5fp0pe.x1qjc9v5.xjbqb8w.x1lcm9me.x1yr5g0i.xrt01vj.x10y3i5r.xr1yuqi.xkrivgy.x4ii5y1.x1gryazu.x15h9jz8.x47corl.xh8yej3.xir0mxb.x1juhsu6 > div > article > div > div._ae65 > div > div > div._ae2s._ae3v._ae3w > section._ae5m._ae5n._ae5o > div > div > span > a > span > span').text
                except NoSuchElementException:
                    likes = "비공개"

                post = driver.current_url.split('/')[-2]
                if content_type == "video":
                    post_url = f"https://www.instagram.com/reel/{post}/"
                else:
                    post_url = f"https://www.instagram.com/p/{post}/"

                rtn.append([count+1, upload_date, content_type, content, likes, comment_count, post_url])
                main_window.log_tableview.setRowCount(len(rtn))
                for j in range(7):
                    main_window.log_tableview.setItem(log_index, j, QTableWidgetItem(str(rtn[log_index][j])))
                log_index += 1
                count += 1
                driver.find_element(By.CSS_SELECTOR, 'body > div.x1n2onr6.xzkaem6 > div.x9f619.x1n2onr6.x1ja2u2z > div > div.x160vmok.x10l6tqk.x1eu8d0j.x1vjfegm > div').click()
                _custom_sleep(1, 2)
        _custom_sleep(4, 5)
        last += row_count

    