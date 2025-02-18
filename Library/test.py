'''
의뢰를 처음 받았을때 그 사이트를 빠르게 테스트하기 위한 라이브러리

테스트 해야할 부분
1. 셀레니움 vs request인가
2. request 쿠키를 사용해서 쉽게 진행할 수 있는가?
3. 셀레니움을 할때 network를 통해서 쉽게 할 수 있는가?
'''

import time
from bs4 import BeautifulSoup
from selenium.webdriver.common.by import By


def request_test(url, headers=None, cookies=None):
    '''
    request를 사용해서 테스트를 진행하는 함수
    '''
    import requests
    response = requests.get(url, headers=headers, cookies=cookies)
    return response.text, response.status_code

def selenium_test(url, headers=None, cookies=None):
    '''
    셀레니움을 사용해서 테스트를 진행하는 함수
    '''
    from selenium import webdriver
    options = webdriver.ChromeOptions()
    driver = webdriver.Chrome(options=options)
    driver.get(url)
    time.sleep(3)
    page = driver.page_source
    driver.quit()
    return page


if __name__ == "__main__":
    url = 'https://www.coupang.com/vp/products/8191041752?itemId=23440066482&vendorItemId=90466927092&q=%EC%82%AC%EA%B3%BC&itemsCount=36&searchId=701d1b327d274d47838dfd2b6ed4d342&rank=1&isAddedCart='

    # PC 헤더
    # headers = {
    #     'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/58.0.3029.110 Safari/537.3'
    # }
    # 모바일 헤더
    headers = {
        'User-Agent': 'Mozilla/5.0 (Linux; Android 6.0; Nexus 5 Build/MRA58N) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/58.0.3029.110 Mobile Safari/537.36'
    }
    cookies = {
        'name': 'value'
    }
    # request_text, request_status_code = request_test(url, headers=headers, cookies=cookies)



    
    # if request_text:
    #     print(request_text)
    #     print('테스트 성공')
    # print(f'테스트 결과 {request_status_code}')
    # 셀레니움을 사용해서 테스트를 진행하는 함수
    
    selenium_rtn = selenium_test(url, headers=headers, cookies=cookies)
    if selenium_rtn:
        print(selenium_rtn)
        print('테스트 성공')


