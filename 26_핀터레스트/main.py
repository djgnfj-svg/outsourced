# 셀레니움 기본 드리이버 초기화
import time
import random
import requests
import os

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.common.exceptions import NoSuchElementException

def _driver_init():
    options = webdriver.ChromeOptions()
    options.add_experimental_option("excludeSwitches", ["enable-logging"])
    options.add_argument("disable-gpu")
    options.add_experimental_option('useAutomationExtension', False)

    driver = webdriver.Chrome(options=options)

    driver.implicitly_wait(8)
    driver.maximize_window()
    return driver

# 커스텀 함수
def _custom_sleep(min=1, max=2.5):
    time.sleep(random.uniform(min, max))

def main():
    driver = _driver_init()
    keyword = "고프코어"
    url = f"https://www.pinterest.co.kr/search/pins/?q={keyword}"
    driver.get(url)
    _custom_sleep(5, 6)
    
    dir_path = "./" + keyword
    if not os.path.exists(dir_path):
        os.makedirs(dir_path)
    
    # 검색결과
    old_list = []
    count = 1
    while True:
        posts = driver.find_elements(By.CLASS_NAME, "Yl-.MIw.Hb7")

        filtered_list = []
        for post in posts:
            if post not in old_list:
                filtered_list.append(post)
        old_list.extend(filtered_list)

        if len(filtered_list) == 0:
            break

        for post in filtered_list:
            # 새창으로열기
            post_url = post.find_element(By.CLASS_NAME, 'Wk9.CCY.S9z.ho-.kVc.xQ4').get_attribute('href')
            driver.execute_script(f"window.open('{post_url}')")
            _custom_sleep()
            driver.switch_to.window(driver.window_handles[1])
            _custom_sleep()

            try:
                img_url = driver.find_element(By.CLASS_NAME, "OVX.lnZ.mQ8.oy8.zI7.iyn.Hsu").find_element(By.TAG_NAME, "img").get_attribute('src')
            except NoSuchElementException:
                img_url = driver.find_element(By.XPATH, '//*[@id="mweb-unauth-container"]/div/div/div[1]/div[3]/div/div/div[1]/div[3]/div/div[3]/div/div/div/div/div/div/div/img').get_attribute('src')
            # 이미지 다운로드
            response = requests.get(img_url)
            with open(f"{dir_path}/{keyword}_{count}.png", "wb") as f:
                f.write(response.content)
            count += 1
            _custom_sleep()

            driver.close()
            driver.switch_to.window(driver.window_handles[0])
            _custom_sleep()
            driver.execute_script(f"arguments[0].scrollIntoView();", post)
            _custom_sleep()
    driver.quit()
    print("완료")

if __name__ == "__main__":
    main()