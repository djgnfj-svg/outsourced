#셀레니움  기본시작
'''
새폴더 만들기
cd 새폴더
python -m venv venv
venv\Scripts\activate
pip install openpyxl selenium requests beautifulsoup4 pyinstaller
pip install https://github.com/pyinstaller/pyinstaller/archive/develop.tar.gz
'''

# 셀레니움 기본 시작

# 셀레니움 기본 드리이버 초기화
import os
import time
import random
import json
import openpyxl

from bs4 import BeautifulSoup

from selenium import webdriver
from selenium.webdriver.common.by import By

def _driver_init():
    options = webdriver.ChromeOptions()
    # 자기 크롬으로
    # user_data = _get_secrets('Chrome')
    # options.add_argument(f"user-data-dir={user_data}")
    
    # options.add_argument("headless")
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

def _get_secrets(name):
    with open('config.json', 'r', encoding='utf-8') as f:
        token = json.load(f)[name]
    return token

# 엑셀스타일
def _style_excel(ws):
    for row in ws.iter_rows(min_row=2, max_row=ws.max_row, min_col=8, max_col=9):
        for cell in row:
            cell.hyperlink = cell.value
            cell.style = "Hyperlink"
    for row in ws.iter_rows(min_row=1, max_row=ws.max_row):
        for cell in row:
            cell.border = openpyxl.styles.Border(left=openpyxl.styles.Side(style='thin'), right=openpyxl.styles.Side(style='thin'), top=openpyxl.styles.Side(style='thin'), bottom=openpyxl.styles.Side(style='thin'))
    ws.auto_filter.ref = ws.dimensions
    ws.auto_filter.add_filter_column(0, ["1", "2", "3", "4", "5", "6", "7", "8", "9", "10"])
    ws.auto_filter.add_sort_condition("A2:A1000")

# 엑셀저장
import re
def _save_excel(result):
    wb = openpyxl.Workbook()
    ws = wb.active
    ws.append(['키워드', '링크','제목', '내용'])

    # 문자열에서 ASCII가 아닌 모든 문자 제거
    for r in result:
        ws.append(r)

    # _style_excel(ws)
    wb.save(f'result_{time.strftime("%Y%m%d_%H%M%S")}.xlsx')

def temp_text(text):
    if text is None:
        text = ''
        return text
    else:
        text = re.sub(r'[\x00-\x1f\x7f-\x9f]', '', text)
    text = text.replace('\n', ' ')
    text = text.replace('\t', ' ')
    text = text.replace('\r', ' ')
    return text


def main():
    try:
        keyword_choice = int(input("1. 키워드 입력 2. 최근트렌드 : "))
        blog_or_news = int(input("1. 블로그 2. 뉴스 : "))
        keyword_count = int(input("키워드 수: (최대 30개) : "))
        article_count = int(input("기사 수: (최대 7개) : "))
        # keyword_choice = 1
        # blog_or_news = 2
        # keyword_count = 10
        # article_count = 1
        if keyword_count > 30 or article_count > 7:
            os.system("msg * 최대 수를 초과했습니다.")
            return
        if keyword_choice not in [1, 2]:
            os.system("msg * 잘못된 입력입니다.")
            return
        if article_count < 1 or keyword_count < 1:
            os.system("msg * 최소 수 미달 입니다.")
            return
        if blog_or_news not in [1, 2]:
            os.system("msg * 잘못된 입력입니다.")
            return
        blog_or_news = 'blog' if blog_or_news == 1 else 'news'
    except:
        os.system('msg * "잘못된 입력입니다."')
        return
    



    keywords = []
    if keyword_choice == 1:
        with open('keywords.txt', 'r', encoding='utf-8') as f:
            keywords = f.read().splitlines()[:keyword_count]
        driver = _driver_init()
        _custom_sleep()
    elif keyword_choice == 2:
        driver = _driver_init()
        driver.get("https://rank.ezme.net/diff/")
        _custom_sleep()
        driver.find_element(By.CLASS_NAME, 'g-recaptcha').click()
        _custom_sleep(5, 6)

        soup = BeautifulSoup(driver.page_source, 'html.parser')
        keywords = soup.find_all('tbody')[1].find_all('tr')

    rtn = []
    count = 0
    for keyword in keywords:
        if keyword_choice == 2:
            for point in keyword.find_all('td')[2:]:
                if count == keyword_count:
                    break
                count += 1
                if point.find('span') is not None:
                    point = point.text.replace(point.find('span').text, '')
                else :
                    point = point.text
                print(f"{count}번째 키워드: {point}")
                # 뉴스 기사일 경우
                if blog_or_news == 'news':
                    url = f"https://search.naver.com/search.naver?where=news&query={point}&sm=tab_opt&sort=0&photo=0&field=0&pd=0&ds=&de=&docid=&related=0&mynews=0&office_type=0&office_section_code=0&news_office_checked=&nso=so%3Ar%2Cp%3Aall&is_sug_officeid=0&office_category=0&service_area=1"
                    driver.get(url)
                    _custom_sleep()
                    soup = BeautifulSoup(driver.page_source, 'html.parser')
                    all_news = soup.find_all('div', class_='news_area')[:article_count]
                    for news in all_news:
                        news_url = news.find('div', class_='info_group').find_all('a')[-1]['href']
                        title = soup.find('a', class_='news_tit').text
                        driver.execute_script(f"window.open('{news_url}');")
                        driver.switch_to.window(driver.window_handles[-1])
                        _custom_sleep(3, 4)
                        soup2 = BeautifulSoup(driver.page_source, 'html.parser')
                        
                        if 'entertain' in driver.current_url:
                            article = soup2.find('div', class_='_article_content')
                        elif 'n.news.naver.com' in driver.current_url:
                            article = soup2.find('article')
                        elif '.sports.naver.com' in driver.current_url:
                            article = soup2.find('article')

                        if article is None:
                            rtn.append([point, news_url, title, ''])
                        else:
                            rtn.append([point, news_url, title, temp_text(article.text)])
                        
                        driver.close()
                        _custom_sleep()
                        driver.switch_to.window(driver.window_handles[0])
                # 블로그일 경우
                else:
                    url = f"https://section.blog.naver.com/Search/Post.naver?pageNo=1&rangeType=ALL&orderBy=sim&keyword={point}"
                    driver.get(url)
                    _custom_sleep()
                    soup = BeautifulSoup(driver.page_source, 'html.parser')
                    all_blogs = soup.find_all('a', class_='desc_inner')[:article_count]
                    for blog in all_blogs:
                        blog_url = blog['href']
                        title = blog.find('span', class_='title').text
                        driver.execute_script(f"window.open('{blog_url}');")
                        driver.switch_to.window(driver.window_handles[-1])
                        _custom_sleep()
                        try:
                            driver.switch_to.frame(driver.find_element(By.ID, 'mainFrame'))
                        except:
                            pass

                        _custom_sleep(3, 4)
                        soup2 = BeautifulSoup(driver.page_source, 'html.parser')
                        if 'blog.naver.com' in blog_url:
                            article = soup2.find('div', class_='se-main-container')
                        else :
                            article = soup2.find('article')
                        driver.close()
                            
                        if article is None:
                            rtn.append([point, blog_url,title, ''])
                        else:
                            rtn.append([point, blog_url,title, temp_text(article.text)])
                        _custom_sleep(3, 4)
                        driver.switch_to.window(driver.window_handles[0])
        else:
            # 뉴스 기사일 경우
            if blog_or_news == 'news':
                url = f"https://search.naver.com/search.naver?where=news&query={keyword}&sm=tab_opt&sort=0&photo=0&field=0&pd=0&ds=&de=&docid=&related=0&mynews=0&office_type=0&office_section_code=0&news_office_checked=&nso=so%3Ar%2Cp%3Aall&is_sug_officeid=0&office_category=0&service_area=1"
                driver.get(url)
                _custom_sleep()
                soup = BeautifulSoup(driver.page_source, 'html.parser')
                all_news = soup.find_all('div', class_='news_area')[:article_count]
                for news in all_news:
                    news_url = news.find('div', class_='info_group').find_all('a')[-1]['href']
                    title = news.find('a', class_='news_tit').text
                    driver.execute_script(f"window.open('{news_url}');")
                    driver.switch_to.window(driver.window_handles[-1])
                    _custom_sleep(3, 4)
                    soup2 = BeautifulSoup(driver.page_source, 'html.parser')
                    
                    if 'entertain' in driver.current_url:
                        article = soup2.find('div', class_='_article_content')
                    elif 'n.news.naver.com' in driver.current_url:
                        article = soup2.find('article')
                    elif '.sports.naver.com' in driver.current_url:
                        article = soup2.find('article')

                    if article is None:
                        rtn.append([keyword, news_url, title, ''])
                    else:
                        rtn.append([keyword, news_url, title, temp_text(article.text)])
                    
                    driver.close()
                    _custom_sleep()
                    driver.switch_to.window(driver.window_handles[0])
            # 블로그일 경우
            else:
                url = f"https://section.blog.naver.com/Search/Post.naver?pageNo=1&rangeType=ALL&orderBy=sim&keyword={keyword}"
                driver.get(url)
                _custom_sleep()
                soup = BeautifulSoup(driver.page_source, 'html.parser')
                all_blogs = soup.find_all('a', class_='desc_inner')[:article_count]
                for blog in all_blogs:
                    blog_url = blog['href']
                    title = blog.find('span', class_='title').text
                    driver.execute_script(f"window.open('{blog_url}');")
                    driver.switch_to.window(driver.window_handles[-1])
                    _custom_sleep()
                    try:
                        driver.switch_to.frame(driver.find_element(By.ID, 'mainFrame'))
                    except:
                        pass

                    _custom_sleep(3, 4)
                    soup2 = BeautifulSoup(driver.page_source, 'html.parser')
                    if 'blog.naver.com' in blog_url:
                        article = soup2.find('div', class_='se-main-container')
                    else :
                        article = soup2.find('article')
                    driver.close()
                        
                    if article is None:
                        rtn.append([keyword, blog_url,title, ''])
                    else:
                        rtn.append([keyword, blog_url,title, temp_text(article.text)])
                    _custom_sleep(3, 4)
                    driver.switch_to.window(driver.window_handles[0])
    _save_excel(rtn)
    driver.quit()

if __name__ == "__main__":
    main()


# 실행파일 만들기
# pyinstaller --onefile  main.py