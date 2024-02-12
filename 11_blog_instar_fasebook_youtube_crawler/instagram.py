
from util import _custom_sleep

from selenium.webdriver.common.by import By
from selenium.common.exceptions import NoSuchElementException

from PySide6.QtWidgets import QTableWidgetItem

def driver_login(driver):
    _custom_sleep(4, 5)

    driver.find_element(By.NAME, "username").send_keys("djgnfj8923@naver.com")
    _custom_sleep(2, 3)
    driver.find_element(By.NAME, "password").send_keys("zptl@3795")
    _custom_sleep(2, 3)
    driver.find_element(By.XPATH, '//*[@id="loginForm"]/div/div[3]').click()
    _custom_sleep(5, 8)
    
def instagram(driver, main_window, url):
    driver.get("https://www.instagram.com/accounts/login/")
    driver_login(driver)
    driver.get(url)
    _custom_sleep(5, 8)

    count = 0
    log_index = 0
    rtn = []
    try:
        driver.find_element(By.XPATH, '/html/body/div[2]/div/div/div[2]/div/div/div[1]/div[1]/div[2]/div[2]/section/main/div/div[3]/div/div[1]/div[1]/a/div[1]/div[2]').click()
    except NoSuchElementException:
        driver_login(driver)
        driver.find_element(By.XPATH, '/html/body/div[2]/div/div/div[2]/div/div/div[1]/div[1]/div[2]/div[2]/section/main/div/div[3]/div/div[1]/div[1]/a/div[1]/div[2]').click()
        driver.get(url)
        _custom_sleep(5, 8)
    while True:
        _custom_sleep(4, 5)
        upload_date = driver.find_element(By.CLASS_NAME, '_aaqe').get_attribute('title')
        try :
            temp = driver.find_element(By.CSS_SELECTOR, 'body > div.x1n2onr6.xzkaem6 > div.x9f619.x1n2onr6.x1ja2u2z > div > div.x1uvtmcs.x4k7w5x.x1h91t0o.x1beo9mf.xaigb6o.x12ejxvf.x3igimt.xarpa2k.xedcshv.x1lytzrv.x1t2pt76.x7ja8zs.x1n2onr6.x1qrby5j.x1jfb8zj > div > div > div > div > div.xb88tzc.xw2csxc.x1odjw0f.x5fp0pe.x1qjc9v5.xjbqb8w.x1lcm9me.x1yr5g0i.xrt01vj.x10y3i5r.xr1yuqi.xkrivgy.x4ii5y1.x1gryazu.x15h9jz8.x47corl.xh8yej3.xir0mxb.x1juhsu6 > div > article > div > div._aatk._aatl._aatm > div > div._aamn > div.x9f619.xjbqb8w.x78zum5.x168nmei.x13lgxp2.x5pf9jr.xo71vjh.x10l6tqk.x1ey2m1c.x13vifvy.x17qophe.xds687c.x1plvlek.xryxfnj.x1c4vz4f.x2lah0s.xdt5ytf.xqjyukv.x1qjc9v5.x1oa3qoh.x1nhvcw1 > div > div > div > ul > li:nth-child(2) > div > div > div > div > div > div > div > div > div > div > div.x9f619.xjbqb8w.x78zum5.x168nmei.x13lgxp2.x5pf9jr.xo71vjh.x10l6tqk.x1ey2m1c.xds687c.x1plvlek.xryxfnj.x1c4vz4f.x2lah0s.xdt5ytf.xqjyukv.x1qjc9v5.x1oa3qoh.x1nhvcw1 > button')
            content_type = "영상"
        except NoSuchElementException:
            try : 
                temp = driver.find_element(By.CSS_SELECTOR, 'body > div.x1n2onr6.xzkaem6 > div.x9f619.x1n2onr6.x1ja2u2z > div > div.x1uvtmcs.x4k7w5x.x1h91t0o.x1beo9mf.xaigb6o.x12ejxvf.x3igimt.xarpa2k.xedcshv.x1lytzrv.x1t2pt76.x7ja8zs.x1n2onr6.x1qrby5j.x1jfb8zj > div > div > div > div > div.xb88tzc.xw2csxc.x1odjw0f.x5fp0pe.x1qjc9v5.xjbqb8w.x1lcm9me.x1yr5g0i.xrt01vj.x10y3i5r.xr1yuqi.xkrivgy.x4ii5y1.x1gryazu.x15h9jz8.x47corl.xh8yej3.xir0mxb.x1juhsu6 > div > article > div > div._aatk._aatl > div > div > div > div > div > div > div > div > div > div.x9f619.xjbqb8w.x78zum5.x168nmei.x13lgxp2.x5pf9jr.xo71vjh.x10l6tqk.x1ey2m1c.xds687c.x1plvlek.xryxfnj.x1c4vz4f.x2lah0s.xdt5ytf.xqjyukv.x1qjc9v5.x1oa3qoh.x1nhvcw1 > button > div')
                content_type = "영상"
            except NoSuchElementException:
                content_type = "사진"
                
        
        content = driver.find_element(By.CLASS_NAME, '_a9zr').text
        
        try :
            likes = driver.find_element(By.CSS_SELECTOR, 'body > div.x1n2onr6.xzkaem6 > div.x9f619.x1n2onr6.x1ja2u2z > div > div.x1uvtmcs.x4k7w5x.x1h91t0o.x1beo9mf.xaigb6o.x12ejxvf.x3igimt.xarpa2k.xedcshv.x1lytzrv.x1t2pt76.x7ja8zs.x1n2onr6.x1qrby5j.x1jfb8zj > div > div > div > div > div.xb88tzc.xw2csxc.x1odjw0f.x5fp0pe.x1qjc9v5.xjbqb8w.x1lcm9me.x1yr5g0i.xrt01vj.x10y3i5r.xr1yuqi.xkrivgy.x4ii5y1.x1gryazu.x15h9jz8.x47corl.xh8yej3.xir0mxb.x1juhsu6 > div > article > div > div._ae65 > div > div > div._ae2s._ae3v._ae3w > section._ae5m._ae5n._ae5o > div > div > span > a > span > span').text
        except NoSuchElementException:
            likes = "비공개"

        post = driver.current_url.split('/')[-2]
        if content_type == "video":
            post_url = f"https://www.instagram.com/reel/{post}/"
        else:
            post_url = f"https://www.instagram.com/p/{post}/"

        rtn.append([count+1, upload_date, content_type, content, likes,"conment_count", post_url])
        main_window.log_tableview.setRowCount(len(rtn))
        for j in range(6):
            main_window.log_tableview.setItem(log_index, j, QTableWidgetItem(str(rtn[log_index][j])))
        log_index += 1
        count += 1

        if count == 10:
            break
        driver.find_element(By.CSS_SELECTOR, 'body > div.x1n2onr6.xzkaem6 > div.x9f619.x1n2onr6.x1ja2u2z > div > div.x1uvtmcs.x4k7w5x.x1h91t0o.x1beo9mf.xaigb6o.x12ejxvf.x3igimt.xarpa2k.xedcshv.x1lytzrv.x1t2pt76.x7ja8zs.x1n2onr6.x1qrby5j.x1jfb8zj > div > div > div > div > div:nth-child(1) > div > div > div._aaqg._aaqh').click()
        _custom_sleep(2, 3)

    return rtn

    