
import time
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By

def get_real_time_trands(trand_count:int, driver:object):
    real_time_url = 'https://signal.bz/'


    driver.get(real_time_url)
    time.sleep(5)

    # 키워드 가져오기
    naver_signal_trands = []
    keywords = driver.find_elements(By.CLASS_NAME, 'rank-text')

    for keyword in keywords:
        naver_signal_trands.append(keyword.text)   

    return naver_signal_trands[:trand_count]


def get_google_trand(trand_count:int, driver:object):
    google_url = 'https://trends.google.co.kr/trends/trendingsearches/daily?geo=KR&hl=ko'

    options = Options()
    options.headless = True
    
    driver = webdriver.Chrome(options=options)
    driver.get(google_url)
    time.sleep(5)


    # 키워드 가져오기
    google_trands = []
    keywords = driver.find_elements(By.CLASS_NAME, 'details-top')
    
    for keyword in keywords:
        google_trands.append(keyword.text)
    
    return google_trands[:trand_count]

def get_trand(trand_count:int):
    options = Options()
    options.headless = True
    
    driver = webdriver.Chrome(options=options)

    google_trands = get_google_trand(trand_count, driver)
    real_time_trands = get_real_time_trands(trand_count, driver)

    driver.quit()
    common_values = set(google_trands) & set(real_time_trands)
    if common_values:
        rtn_trand = list(set(google_trands) - common_values)
    else:
        rtn_trand = google_trands

    return rtn_trand