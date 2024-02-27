
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.common.exceptions import NoSuchElementException

from login import auction_log
from util import _custom_sleep

def auction(driver: webdriver.Chrome, action_urls):
    auction_log(driver)
    action_rtn = []
    for url in action_urls:
        if url is None:
            action_rtn.append([None, None])
            continue
        if 'auction' not in url:
            action_rtn.append([None, None])
            continue
        driver.get(url)
        _custom_sleep(5,6)

        #판매종료 확인
        pass        
