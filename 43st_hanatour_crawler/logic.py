
from selenium import webdriver
from selenium.webdriver.common.by import By
from utils import _custom_sleep

from datetime import datetime

def _main_logic(driver: webdriver.Chrome, keyword: str):
    max_page = 10
    rtn = []
    print("start_time : ", datetime.now().strftime("%Y-%m-%d %H:%M:%S"))
    driver.get(f'https://www.hanatour.com/all-search?page=1&tab=package&keyword={keyword}')
    _custom_sleep()

    # 메인 로직
    now_page = 1
    while now_page <= max_page:
        posts = driver.find_element(By.CLASS_NAME, 'list.pkg').find_elements(By.TAG_NAME, 'li')
        if posts == []:
            break
        for post in posts:
            post.click()
            driver.switch_to.window(driver.window_handles[1])
            title = driver.find_element(By.CLASS_NAME, 'item_title').text
            tags = driver.find_element(By.ID, 'ulTag').find_elements(By.TAG_NAME, 'li')
            
            #tags로 포커스이동
            driver.execute_script("arguments[0].scrollIntoView();", tags[0])
            for tag in tags:
                if "후기" in tag.text:
                    tag.click()
                    break
            now_coment_page = 1
            while True:
                try :
                    _reviews = driver.find_element(By.CLASS_NAME, 'list_review_v2')
                    reviews = _reviews.find_elements(By.XPATH, 'li')
                except:
                    break
                else:
                    for review in reviews:
                        coment = review.find_element(By.CLASS_NAME, 'review_cont.con').text.replace('\n', ' ')
                        age = review.find_element(By.XPATH, './div[1]/div/span[4]').text.replace('\n', '')
                        tag = review.find_element(By.CLASS_NAME, 'review_cate').text.replace('\n', '')
                        rtn.append([keyword, title, driver.current_url, coment, tag, age])
                    try:
                        page_nate = driver.find_element(By.CLASS_NAME, 'cont_unit.rating_list').find_element(By.CLASS_NAME, 'paginate')
                        coment_pages = page_nate.find_element(By.TAG_NAME, 'span').find_elements(By.TAG_NAME, 'a')
                        for page in coment_pages:
                            if page.text == str(now_coment_page + 1):
                                page.click()
                                _custom_sleep()
                                now_coment_page += 1
                                break
                        else:
                            try:
                                page_nate = driver.find_element(By.CLASS_NAME, 'cont_unit.rating_list').find_element(By.CLASS_NAME, 'paginate')
                                page_nate.find_element(By.CLASS_NAME, 'direction.next').click()
                                now_coment_page += 1
                                _custom_sleep()
                            except Exception as e:
                                break
                    except:
                        break
            driver.close()
            driver.switch_to.window(driver.window_handles[0])
            _custom_sleep(1,1.1)
        now_page += 1
        driver.get(f'https://www.hanatour.com/all-search?page={now_page}&tab=package&keyword={keyword}')
        _custom_sleep()
    print("end_time : ", datetime.now().strftime("%Y-%m-%d %H:%M:%S"))
    return rtn