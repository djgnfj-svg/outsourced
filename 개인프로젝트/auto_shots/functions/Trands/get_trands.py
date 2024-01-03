from selenium.webdriver.common.by import By

from functions.Utils.utils import custom_sleep

def get_google_trands(trand_count:int, country, driver:object):
    if country == 'KR':
        google_url = 'https://trends.google.co.kr/trends/trendingsearches/daily?geo=KR&hl=ko'
    elif country == 'JP':
        google_url = 'https://trends.google.co.kr/trends/trendingsearches/daily?geo=JP&hl=ko'

    driver.get(google_url)
    custom_sleep()

    # 키워드 가져오기
    google_trands = []
    keywords = driver.find_elements(By.CLASS_NAME, 'details-top')
    
    for keyword in keywords:
        google_trands.append(keyword.text)
    
    return google_trands[:trand_count]

def get_real_time_trands(trand_count:int, country, driver:object):
    if country == 'KR':
        real_time_url = 'https://signal.bz/'
    elif country == 'JP':
        # TODO : 일본어 실시간 트랜드 가져오기
        real_time_url = 'https://search.yahoo.co.jp/realtime'

    driver.get(real_time_url)
    custom_sleep(5)

    # 키워드 가져오기
    naver_signal_trands = []
    if country == 'KR':
        keywords = driver.find_elements(By.CLASS_NAME, 'rank-text')
    elif country == 'JP':
        keywords = driver.find_elements(By.CLASS_NAME, 'Trend_container__OK5FG')

    for keyword in keywords:
        naver_signal_trands.append(keyword.text)   

    return naver_signal_trands[:trand_count]

def get_Trands(trand_count, country, driver):
    # 1. 구글 트랜드 가져오기

    google_trands = get_google_trands(trand_count, country, driver)

    # 2. 실시간 트랜드 가져오기
    real_time_trands = get_real_time_trands(trand_count, country, driver)

    # 4.트랜드 우위 비교 로직
    # TODO : 현재 겹치면 으로 되어있고 1등이라든지 2등이라든지 화제의 값은 빠져있음...
    ## 중복되는 키워드가 있으면 그 키워드를 우선순위로 둔다.
    ## 중복되는 키워드가 없으면 구글 트랜드를 우선순위로 둔다.
    common_values = set(google_trands) & set(real_time_trands)
    if common_values:
        rtn_trand = list(common_values) + list(set(google_trands) - common_values)
    else:
        rtn_trand = google_trands

    return rtn_trand