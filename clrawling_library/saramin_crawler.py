
import requests
import time

from bs4 import BeautifulSoup

def saramin_crawler(keyword:str):
    keywords = keyword.split()
    keyword = keywords[0]
    for i in range(1, len(keywords)):
        keyword += "+" + keywords[i]

    # 1. Open saramin link
    headers = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/58.0.3029.110 Safari/537.3'}
    response = requests.get("https://www.saramin.co.kr/zf_user/search?searchword={}".format(keyword), headers=headers)
    soup = BeautifulSoup(response.content, 'html.parser')

    time.sleep(5)

    # 2. Get job info
    job_list = []
    job_list = soup.select('div.item_recruit')
    for job in job_list:
        title = job.find('h2', {'class': 'job_tit'}).text.strip()
        company = job.find('strong', {'class': 'corp_name'}).text.strip()
        location = job.find('div', {'class': 'job_condition'}).text.strip()
        print(f"직무명: {title}, 회사명: {company}, 위치: {location}")
    
    