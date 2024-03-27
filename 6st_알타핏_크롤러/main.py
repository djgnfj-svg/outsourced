import time
import pandas as pd

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.common.exceptions import NoSuchElementException
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

def check_url(url):
    if "http://alcort.mywisa.com/shop/detail.php?pno=" in url:
        return True
    else:
        return False

if __name__ == "__main__":
    # URL 변경
    url = "http://alcort.mywisa.com/shop/detail.php?pno=34173CB38F07F89DDBEBC2AC9128303F&rURL=http%3A%2F%2Falcort.mywisa.com%2Fshop%2Fbig_section.php%3Fcno1%3D1001&ctype=1&cno1=1001"
    
    # 셀레니움 웹 드라이버 생성
    options = webdriver.ChromeOptions()
    options.add_experimental_option("excludeSwitches", ["enable-logging"])

    driver = webdriver.Chrome(options=options)
    driver.maximize_window()
    if not check_url(url):
        print("url이 잘못되었습니다.")
        exit(1)
    driver.get(url)
    driver.implicitly_wait(3)

    try :
        driver.find_element(By.CLASS_NAME, 'more').click()
    except NoSuchElementException:
        print("더보기 버튼이 없습니다.")
        driver.quit()
        exit(1)

    time.sleep(2)
    result = []
    while True:
        WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.XPATH, '//*[@id="revWriteAjaxDiv"]/div/div[2]')))
        temp = driver.find_element(By.XPATH, '//*[@id="revWriteAjaxDiv"]/div/div[2]')
        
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
            # 'move.next' 클래스를 가진 요소가 로드될 때까지 기다립니다.
            next_button = WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.CLASS_NAME, 'move.next')))
            next_button.click()
        except:
            print("더보기 버튼이 없습니다.")
            break
        result.append(temp)
        print(len(result))
        # 작업속도
        time.sleep(1)
        

    from openpyxl import Workbook

    # result 엑셀로 저장
    df = pd.DataFrame(result, columns=['제목', '내용', '아이디', '평점'])
    df.to_excel('result.xlsx', index=False)


    wb = Workbook()
    ws = wb.active
    ws.append(['제목', '내용', '아이디', '평점'])
    for index, row in df.iterrows():
        ws.append(row.tolist())

    ws.column_dimensions['A'].width = 50
    ws.column_dimensions['B'].width = 100
    ws.column_dimensions['C'].width = 20
    ws.column_dimensions['D'].width = 20

    wb.save("result.xlsx")

    driver.quit()