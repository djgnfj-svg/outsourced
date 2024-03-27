import json
import os
import random
import requests
import warnings
import asyncio
import time


from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from bs4 import BeautifulSoup
from telegram import Bot


class TelegramNotifier:
    def __init__(self, token, chat_id):
        if not token:
            raise ValueError("토큰이 없습니다.")
        self.bot = Bot(token=token)
        self.chat_id = chat_id
    async def send_message(self, message):
        await self.bot.send_message(self.chat_id, message)

def custom_sleep():
    time.sleep(random.uniform(1, 2))

def get_secrets(name):
    with open('secrets.json', 'r', encoding='utf-8') as f:
        token = json.load(f)[name]
    return token

def initialize_webdriver(keyword):
    options = webdriver.ChromeOptions()
    options.add_experimental_option("excludeSwitches", ["enable-logging"])
    options.add_argument('--no-sandbox')
    options.add_argument('--disable-dev-shm-usage')
    options.add_argument('--ignore-certificate-errors')
    options.add_argument("user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/116.0.0.0 Safari/537.36")

    current_directory = os.path.dirname(os.path.abspath(__file__))
    chrome_driver_path = os.path.join(current_directory, 'chromedriver.exe')
    service = Service(executable_path=chrome_driver_path)
    driver = webdriver.Chrome(service=service, options=options)
    driver.implicitly_wait(10)
    driver.maximize_window()
    driver.get(f"https://www.teamblind.com/kr/search/{keyword}")
    custom_sleep()
    return driver    

def extract_links(driver, old_links):
    new_links = []
    driver.find_element(By.CSS_SELECTOR, '.sort .state').click()
    custom_sleep()

    driver.find_element(By.ID, "search_sort").find_elements(By.TAG_NAME, "a")[-1].click()
    custom_sleep()

    try:
        html = driver.page_source
        soup = BeautifulSoup(html, "html.parser")
        article_title_lst = soup.select("div.article-list-pre>div.tit")
        for _, title in enumerate(article_title_lst):
            key = title.find("h3").text.strip()
            link = title.find("a").attrs['href']
            link = "https://www.teamblind.com"+ link
            if (key, link) not in old_links:
                new_links.append((key, link))
    except Exception as e:
        print(f"Error while extracting links: {e}")
        print("해당 링크가 수정되어서 가져올 수 없습니다 다음으로 넘어갑니다.")
    return new_links


def init_old_links(driver):
    old_list = []
    driver.find_element(By.CSS_SELECTOR, '.sort .state').click()
    custom_sleep()

    driver.find_element(By.ID, "search_sort").find_elements(By.TAG_NAME, "a")[-1].click()
    custom_sleep()

    try:
        html = driver.page_source
        soup = BeautifulSoup(html, "html.parser")
        article_title_lst = soup.select("div.article-list-pre>div.tit")
        for _, title in enumerate(article_title_lst):
            key = title.find("h3").text.strip()
            link = title.find("a").attrs['href']
            link = "https://www.teamblind.com"+ link
            old_list.append((key, link))
    except Exception as e:
        print(f"Error while extracting links: {e}")
        print("해당 링크가 수정되어서 가져올 수 없습니다 다음으로 넘어갑니다.")
    return old_list

# 메인 로직 실행 함수
def main():
    crolling_time = 3
    # 반복 주기
    again_count = 1500


    token = get_secrets("TOKEN")
    keyword = get_secrets("KEYWORD")
    chat_id = get_secrets("CHAT_ID")

    asyncio.run(TelegramNotifier(token, chat_id).send_message(f"{keyword} 검색초기화를 시작합니다."))
    asyncio.run(TelegramNotifier(token, chat_id).send_message(f"{keyword} 탐색을 시작합니다. 이제부터 새로운 글이있다면 제목과 링크가 전송됩니다."))

    driver = initialize_webdriver(keyword)
    link_open = True
    while True:
        old_links = init_old_links(driver)
        try :
            for _ in range(again_count):
                new_links = extract_links(driver, old_links)
                if new_links == [] and link_open:
                    asyncio.run(TelegramNotifier(token, chat_id).send_message(f"새로운 링크가 없습니다. 새로운 글이 나올때까지 {crolling_time}초 간격으로 탐색하겠습니다."))
                    link_open = False
                else :
                    for title, link in new_links:
                        asyncio.run(TelegramNotifier(token, chat_id).send_message(f"제목: {title}\n링크: {link}"))
                    if new_links != []:
                        link_open = True
                old_links.extend(new_links)
                time.sleep(crolling_time)
            driver.close()
            driver.quit( )
            old_links.clear()
            time.sleep(30)
            driver = initialize_webdriver(keyword)
        except Exception as e:
            print(e)
            driver.close()
            driver.quit( )
            old_links.clear()
            time.sleep(30)
            driver = initialize_webdriver(keyword)

if __name__ == "__main__":
    main()
