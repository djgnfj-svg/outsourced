import requests

from functions.Utils.get_secrets import get_secrets

from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.alert import Alert
from functions.Utils.utils import custom_sleep

def auto_upload_tstory(title, content, driver):
    tstory_url = "https://all-record-korea.tistory.com/manage/posts"


    driver.get(tstory_url)
    custom_sleep()

    driver.find_element(By.CLASS_NAME, "link_write").click()
    custom_sleep()

    #alert 가 있다면 취소누르기
    try:
        da = Alert(driver)
        da.dismiss()
    except:
        pass
    custom_sleep()

    # 마크다운으로 들어가기
    driver.find_element(By.XPATH, '//*[@id="editor-mode-layer-btn-open"]').click()
    custom_sleep()
    driver.find_element(By.XPATH, '//*[@id="editor-mode-markdown"]').click()
    custom_sleep()
    da = Alert(driver)
    da.accept()
    custom_sleep()

    title_area = driver.find_element(By.ID, 'post-title-inp')
    title_area.send_keys(title, Keys.TAB, Keys.TAB, content)
    custom_sleep()



    driver.find_element(By.XPATH, '//*[@id="publish-layer-btn"]').click()
    custom_sleep()

    driver.find_element(By.XPATH,'//*[@id="open20"]').click()
    custom_sleep()

    driver.find_element(By.XPATH, '//*[@id="publish-btn"]').click()
    custom_sleep()


def auto_upload(title, content, driver):
    auto_upload_tstory(title, content, driver)