import time
import pandas as pd

from selenium import webdriver
from selenium.webdriver.common.by import By

def check_url(url):
    if "http://alcort.mywisa.com/shop/detail.php?pno=" in url:
        return True
    else:
        return False

if __name__ == "__main__":
    # 셀레니움 웹 드라이버 생성
    options = webdriver.ChromeOptions()
    options.add_experimental_option("excludeSwitches", ["enable-logging"])

    driver = webdriver.Chrome(options=options)
    driver.maximize_window()
    # url = http://alcort.mywisa.com/shop/detail.php?pno=37693CFC748049E45D87B8C7D8B9AACD&rURL=http%3A%2F%2Falcort.mywisa.com%2Fshop%2Fbig_section.php%3Fcno1%3D1001&ctype=1&cno1=1001
    url = "http://alcort.mywisa.com/shop/detail.php?pno=6EA9AB1BAA0EFB9E19094440C317E21B&rURL=http%3A%2F%2Falcort.mywisa.com%2Fshop%2Fbig_section.php%3Fcno1%3D1001&ctype=1&cno1=1001"
    if not check_url(url):
        print("url이 잘못되었습니다.")
        exit(1)
    driver.get(url)
    driver.implicitly_wait(3)


    driver.find_element(By.CLASS_NAME, 'more').click()
    time.sleep(3)
    result = []
    while True:
        temp = driver.find_element(By.XPATH, '//*[@id="revWriteAjaxDiv"]/div/div[2]')
        
        # 제목, 내용, 아이디, 평점 입니다.
        #제목
        title = temp.find_element(By.CLASS_NAME, 'subject').text
        #내용
        content = temp.find_element(By.CLASS_NAME, 'content').text
        #아이디
        id = temp.find_element(By.CLASS_NAME, 'name').text
        id = id.replace(' | :', "")
        #평점
        score = temp.find_element(By.CLASS_NAME, 'score').text
        
        temp = [title, content, id, score]
        try :
            driver.find_element(By.CLASS_NAME, 'move.next').click()
        except:
            break
        print(temp)
        result.append(temp)
        time.sleep(1)

    # result 엑셀로 저장
    df = pd.DataFrame(result, columns=['제목', '내용', '아이디', '평점'])
    df.to_excel('result.xlsx', index=False)

    driver.quit()