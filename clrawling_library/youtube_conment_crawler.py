import time

from selenium.webdriver.common.by import By


def youtube_conment_crawler(driver:object, video_link:str):
    # 1. Open video link
    driver.get(video_link)
    time.sleep(5)

    # 2. Scroll down to the bottom of the page
    #    to load all coments
    last_height = driver.execute_script("return document.documentElement.scrollHeight")
    while True:
        driver.execute_script("window.scrollTo(0, document.documentElement.scrollHeight);")
        time.sleep(3)
        new_height = driver.execute_script("return document.documentElement.scrollHeight")
        if new_height == last_height:
            break
        last_height = new_height

    # 3. Get coments(지금은 아무것도 없이 그냥 댓글만 가져왔음 추후 이름, 좋아요등 추가)
    
    comments_info = []
    comment_elements = driver.find_elements(By.XPATH, '//*[@id="comment"]')  # 댓글 요소
    for comment_element in comment_elements:
        comment_text = comment_element.find_element(By.ID, 'comment-content')  # 댓글 텍스트
        like_count = comment_element.find_element(By.ID, 'vote-count-middle')  # 좋아요 수

        comments_info.append({
            'comment': comment_text.text,
            'likes': like_count.text  # 좋아요 수는 문자열로 반환될 수 있음
        })
    
    return comments_info