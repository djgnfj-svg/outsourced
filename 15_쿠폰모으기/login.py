from selenium import webdriver
from selenium.webdriver.common.by import By

from util import _custom_sleep, _get_secrets

 
def lotte_log(driver: webdriver.Chrome):
    id = _get_secrets('lotte_id')
    pw = _get_secrets('lotte_pw')

    driver.get('https://www.lotteon.com/p/member/login/common')
    _custom_sleep()
    id_element = driver.find_element(By.ID, 'inId')
    id_element.clear()
    _custom_sleep()
    id_element.send_keys(id)
    _custom_sleep()
    driver.find_element(By.XPATH, '//*[@id="Password"]').clear()
    driver.find_element(By.XPATH, '//*[@id="Password"]').send_keys(pw)
    _custom_sleep()
    driver.find_element(By.XPATH, '//*[@id="content"]/div[1]/div[1]/div/div[2]/button').click()
    _custom_sleep(8,10)




def gmarket_log(driver: webdriver.Chrome):
    id = _get_secrets("gmarket_id")
    pw = _get_secrets("gmarket_pw")

    driver.get('https://signin.gmarket.co.kr/LogIn/LogIn?URL=http://myg.gmarket.co.kr/')
    driver.find_element(By.XPATH, '//*[@id="typeMemberInputId"]').clear()
    _custom_sleep(1,2)
    driver.find_element(By.XPATH, '//*[@id="typeMemberInputId"]').send_keys(id)
    _custom_sleep()
    
    driver.find_element(By.XPATH, '//*[@id="typeMemberInputPassword"]').clear()
    _custom_sleep(1,2)
    driver.find_element(By.XPATH, '//*[@id="typeMemberInputPassword"]').send_keys(pw)
    _custom_sleep()
    driver.find_element(By.XPATH, '//*[@id="btn_memberLogin"]').click()
    _custom_sleep(8,10)