
from util import _custom_sleep

from selenium.webdriver.common.by import By


def driver_login(driver):
    driver.get("https://www.instagram.com/accounts/login/")
    _custom_sleep(2, 3)

    driver.find_element(By.NAME, "username").send_keys("djgnfj8923@naver.com")
    _custom_sleep(1, 2)
    driver.find_element(By.NAME, "password").send_keys("zptl@3795")
    _custom_sleep(1, 2)
    driver.find_element(By.XPATH, '//*[@id="loginForm"]/div/div[3]').click()
    _custom_sleep(5, 8)
    
def instagram(driver, main_window, url):
    driver_login(driver)
    driver.get(url)
    _custom_sleep(3, 5)
    