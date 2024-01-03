import datetime
import time
from urllib.parse import urlparse
import requests
from selenium import webdriver
from bs4 import BeautifulSoup
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options

def get_title_content(driver):
    netloc = urlparse(driver.current_url).netloc
    news_kind = netloc.split('.')[0]

    response = requests.get(driver.current_url)
    html = response.text
    soup = BeautifulSoup(html, 'html.parser')
    
    if news_kind == 'sports':
        title = soup.find('h4', {'class': 'title'})
        content_id = 'newsEndContents'
    elif news_kind == 'entertain': # 연예
        title = soup.find('h2', {'class' : 'end_tit'})
        content_id = 'articeBody' #바꿔야됨
    elif news_kind == 'n': #정치 등등
        title = soup.find('div', {'class': 'media_end_head_title'})
        content_id = 'newsct_article' #바꿔야됨
    else:
        print('뉴스 종류가 없습니다.')
        return None, None

    content = soup.find('div', {'id': content_id})

    for unwanted in content.findAll('p'):
        unwanted.decompose()

    for unwanted in content.findAll('div'):
        unwanted.decompose()
    
    title = title.text.replace('\n', '')
    content = content.text.replace('\n', '')
    return title, content

def get_naver_news_title_contents(news_count, trands):
    # 네이버뉴스 id 규칙
    naver_news_count = 30
    options = Options()
    options.headless = True
    driver = webdriver.Chrome(options=options)
    trand_news_titles = []
    trand_news_contents = []
    for keyword in trands:
        naver_url = 'https://search.naver.com/search.naver?where=news&query={}&\
            sm=tab_opt&sort=0&photo=0&field=0&pd=0&ds=&de=&docid=&related=0&mynews=0&\
                office_type=0&office_section_code=0&news_office_checked=&nso=so%3Ar%2Cp%3Aall%2Ca%3Aall&is_sug_officeid=0&\
                    office_category=0&service_area=1'.format(keyword)
        driver.get(naver_url)
        time.sleep(5)

        titles = []
        contents = []
        news_id = 1
        while len(titles) < news_count and news_id <= naver_news_count:
            try:
                news = driver.find_element(By.XPATH, '//*[@id="sp_nws{}"]/div/div/div[1]/div[2]/a[2]'.format(news_id))
                news.click()
            except:
                # 뉴스가 없을 경우
                print('네이버 뉴스가 아니여서 id가 꼬여있습니다. 그래서 다음으로 넘어갑니다, 현재 id: {}'.format(news_id))
                news_id += 1
                continue
            time.sleep(5)

            # 제목과 본문 가져오기
            driver.switch_to.window(driver.window_handles[1])    
            title, content = get_title_content(driver)

            titles.append(title)
            contents.append(content)

            driver.close()
            driver.switch_to.window(driver.window_handles[0])
            time.sleep(5)

            if len(titles) >= news_count:
                print('뉴스의 개수가 3개가 넘어서 종료합니다.')
                break
            news_id += 1
        if news_id >= naver_news_count:
            print('뉴스가 3개이하입니다.')
            exit()

        trand_news_titles.append(titles)
        trand_news_contents.append(contents)
    driver.quit()
    return trand_news_titles, trand_news_contents

def get_news(news_count, trands):
    news_title, news_counten = get_naver_news_title_contents(news_count, trands)
    
    today = datetime.date.today()
    today_str = today.strftime("%Y.%m.%d")

    file_name = '{}_news.txt'.format(today_str)
    
    sub_title = "기사 제목"
    sub_content = "기사 내용"
        
    page_index = 1
    with open(file_name, 'w', encoding='utf-8') as f:
        for news_index, (titles, contents) in enumerate(zip(news_title, news_counten)):
            for title, content in zip(titles, contents):
                f.write('page {}/{}\n'.format(page_index, len(titles)))
                f.write('{} :{}\n'.format(sub_title, title))
                f.write('{} :{}\n\n'.format(sub_content, content))
                page_index += 1

            if news_index != len(news_title) - 1:  # 마지막 뉴스가 아닌 경우에만 구분선을 출력합니다.
                f.write('------------------------------------------\n')
            news_index += 1
            page_index = 1

    time.sleep(5)
    return news_title, news_counten, file_name