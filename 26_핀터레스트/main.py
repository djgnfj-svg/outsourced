# 셀레니움 기본 드리이버 초기화
import time
import random
import requests
import os
import json

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.common.exceptions import NoSuchElementException

from bs4 import BeautifulSoup

def _driver_init(me=False):
    options = webdriver.ChromeOptions()
    # 자기 크롬으로
    if me:
        user_data = _get_secrets('Chrome')
        options.add_argument(f"user-data-dir={user_data}")
    else:
        pass
    options.add_argument("--disable-blink-features=AutomationControlled")  # 로봇이 아니라는 옵션 설정
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("disable-gpu")
    options.add_argument("user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36")
    options.add_experimental_option("excludeSwitches", ["enable-logging"])
    options.add_experimental_option("excludeSwitches", ["enable-automation"])
    options.add_experimental_option('useAutomationExtension', False)

    driver = webdriver.Chrome(options=options)

    driver.implicitly_wait(8)
    driver.maximize_window()
    return driver

def _get_secrets(name):
    with open('user.json', 'r', encoding='utf-8') as f:
        token = json.load(f)[name]
    return token

# 커스텀 함수
def _custom_sleep(min=1, max=2.5):
    time.sleep(random.uniform(min, max))

def main():
    driver = _driver_init(me=True)
    keyword = "gorpcorelook"
    url = f"https://www.pinterest.co.kr/search/pins/?q={keyword}"
    driver.get(url)
    _custom_sleep(5, 6)
    
    secret_driver = _driver_init()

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
            try:
                post = post.find_element(By.CLASS_NAME, 'Wk9.xQ4.CCY.S9z.DUt.kVc.agv.LIa')
            except NoSuchElementException:
                continue
            if "검색어" in post.text:
                continue
            post_url = post.get_attribute('href')
            secret_driver.get(post_url)
            _custom_sleep()

            soup = BeautifulSoup(secret_driver.page_source, 'html.parser')
            element = soup.find("div", {"class": "tBJ dyH iFc sAJ B1n tg7 IZT H2s"})
            if element and element.text == "사용할 수 없음":
                continue

            try:
                img_url = secret_driver.find_element(By.CLASS_NAME, "OVX.lnZ.mQ8.oy8.zI7.iyn.Hsu").find_element(By.TAG_NAME, "img").get_attribute('src')
            except NoSuchElementException:
                img_url = secret_driver.find_element(By.XPATH, '//*[@id="mweb-unauth-container"]/div/div/div[1]/div[3]/div/div/div[1]/div[3]/div/div[3]/div/div/div/div/div/div/div/img').get_attribute('src')
            # 이미지 다운로드
            response = requests.get(img_url)
            with open(f"{dir_path}/{keyword}_{count}.png", "wb") as f:
                f.write(response.content)
            count += 1
            _custom_sleep()
            # driver.close()
            # driver.switch_to.window(driver.window_handles[0])
            _custom_sleep()
            driver.execute_script(f"arguments[0].scrollIntoView();", post)
            _custom_sleep()
    driver.quit()
    secret_driver.quit()
    print("완료")

if __name__ == "__main__":
    main()

            # if test_count < 60:
            #     driver.execute_script(f"arguments[0].scrollIntoView();", post)
            #     test_count += 1
            #     count += 1
            #     continue