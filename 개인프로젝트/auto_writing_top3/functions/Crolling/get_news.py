import datetime
from selenium.webdriver.common.by import By
from functions.Crolling.naver_news_utils import get_title_content
from functions.Crolling.yahoo_news_utils import get_yahoo_title_content

from functions.Utils.utils import custom_sleep


def get_naver_news_title_contents(news_count, trands, driver:object):
    # 네이버뉴스 id 규칙
    naver_news_count = 30

    trand_news_titles = []
    trand_news_contents = []
    for keyword in trands:
        naver_url = 'https://search.naver.com/search.naver?where=news&query={}&\
            sm=tab_opt&sort=0&photo=0&field=0&pd=0&ds=&de=&docid=&related=0&mynews=0&\
                office_type=0&office_section_code=0&news_office_checked=&nso=so%3Ar%2Cp%3Aall%2Ca%3Aall&is_sug_officeid=0&\
                    office_category=0&service_area=1'.format(keyword)
        driver.get(naver_url)
        custom_sleep()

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
            custom_sleep()

            # 제목과 본문 가져오기
            driver.switch_to.window(driver.window_handles[1])    
            title, content = get_title_content(driver)

            titles.append(title)
            contents.append(content)

            driver.close()
            driver.switch_to.window(driver.window_handles[0])
            custom_sleep()

            if len(titles) >= news_count:
                print('뉴스의 개수가 3개가 넘어서 종료합니다.')
                break
            news_id += 1
        if news_id >= naver_news_count:
            print('핫한 주제가 아닙니다..')
            exit()

        trand_news_titles.append(titles)
        trand_news_contents.append(contents)
    return trand_news_titles, trand_news_contents


def get_yahoo_news_title_contents(news_count, trands, driver:object):
    yahoo_news_count = 30
    yahoo_url = "https://news.yahoo.co.jp/search?rkf=2&ei=UTF-8&p={}"

    # 다음 sc-hoEVvZ xBZEU newsFeed_item_link 클래스를 가지고 있는 a태그의 href를 가져온다.
    yahoo_news_titles = []
    yahoo_news_contents = []
    for keyword in trands:
        driver.get(yahoo_url.format(keyword))
        custom_sleep()

        titles = []
        contents = []
        news_id = 1
        while len(titles) < news_count  and news_id <= yahoo_news_count:
            try:
                news = driver.find_element(By.XPATH, '//*[@id="contentsWrap"]/div/div[3]/div/ol/li[{}]/a/div'.format(news_id))
                news.click()
            except:
                # 뉴스가 없을 경우
                print('야후 뉴스가 아니여서 id가 꼬여있습니다. 그래서 다음으로 넘어갑니다, 현재 id: {}'.format(news_id))
                news_id += 1
                continue
            custom_sleep()

            # 제목과 본문 가져오기
            title, content = get_yahoo_title_content(driver)
            driver.back()

            titles.append(title)
            contents.append(content)
            custom_sleep()

            if len(titles) >= news_count:
                print('뉴스의 개수가 {}개가 넘어서 종료합니다.'.format(news_count))
                break
            news_id += 1
        if news_id >= 30:
            print('핫한 주제가 아닙니다..')
            exit()

        yahoo_news_titles.append(titles)
        yahoo_news_contents.append(contents)
    return yahoo_news_titles, yahoo_news_contents

def get_news(news_count, trands, country, driver:object):
    '''
    기사의 출력은 항상 다음의 형태를 띄어야 한다.
    title, ctontents는 모두 1차원 list형태로 출력되어야 한다.

    
    '''
    # 1. 네이버 뉴스 가져오기(한국일 경우)
    if country == 'KR':
        news_title, news_counten = get_naver_news_title_contents(news_count, trands, driver)
    
    # 2. 야후 일본 뉴스 가져오기(일본일 경우)
    elif country == 'JP':
        news_title, news_counten = get_yahoo_news_title_contents(news_count, trands, driver)
    # 3. 미국 뉴스 가져오기(미국일 경우)

    # 4. 중국 뉴스 가져오기(중국일 경우) 중국뉴스는 다른나라에도 들을수 있음
    
    # 5. 뉴스 파싱하기
    today = datetime.date.today()
    today_str = today.strftime("%Y.%m.%d")
    #추후 나라이름 추가
    file_name = '{}_{}_news.txt'.format(today_str, country)
    
    if country == 'KR':
        sub_title = "기사 제목"
        sub_content = "기사 내용"
    elif country == 'JP':
        sub_title = "記事のタイトル"
        sub_content = "記事の内容"
        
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

    custom_sleep()
    return news_title, news_counten, file_name