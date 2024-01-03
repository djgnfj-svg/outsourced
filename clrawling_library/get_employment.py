import time
from bs4 import BeautifulSoup
import requests
import pandas as pd

from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By


def jobkorea_crawler(keyword):
    # 키워드를 '+'로 연결하여 URL에 삽입하기 적합한 형태로 변환
    keywords = keyword.split()
    keyword = '%20'.join(keywords)

    # 잡코리아 검색 URL (예시 URL, 실제 URL에 맞게 수정 필요)
    url = "https://www.jobkorea.co.kr/Search/?stext={}".format(keyword)

    headers = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/58.0.3029.110 Safari/537.3'}
    response = requests.get(url, headers=headers)
    soup = BeautifulSoup(response.content, 'html.parser')

    time.sleep(5)

    # 채용 공고 목록 가져오기 (클래스 이름은 웹사이트에 따라 다름)
    job_list = soup.select('li.list-post')
    rtn = []
    for job in job_list:
        # 각 채용 공고의 제목과 회사명 추출 (클래스 이름은 웹사이트에 따라 다름)
        title = job.find('div', {'class': 'post-list-info'}).text.strip()
        company = job.find('div', {'class': 'post-list-corp'}).text.strip()
        rtn.append([title, company])

    return rtn


def saramin_info(keyword):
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
    rtn = []
    for job in job_list:
        title = job.find('h2', {'class': 'job_tit'}).text.strip()
        company = job.find('strong', {'class': 'corp_name'}).text.strip()
        rtn.append([title, company])

    return rtn


def remove_duplicates(lst):
    return [list(t) for t in set(tuple(row) for row in lst)]

if __name__ == '__main__':
    # employment_positions = ["Python", "파이썬 백엔드", "Django"]
    employment_positions = ["Python"]

    result = []
    for position in employment_positions:
        saramin = saramin_info(position)
        job_korea = jobkorea_crawler(position)
        
        rnt = remove_duplicates(saramin + job_korea)
        
        for i in rnt:
            result.append([i[0], i[1]])
            print("공고명 : " + i[0])
            print("회사명 : " + i[1])
    
    # Save as Excel file
    df = pd.DataFrame(result, columns=["공고명", "회사명"])
    df.to_excel("employment_list.xlsx", index=False)