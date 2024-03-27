import json
import random
import time
import os

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


from openpyxl import Workbook
from datetime import datetime

def get_secrets(name):
    with open('user.json', 'r', encoding='utf-8') as f:
        token = json.load(f)[name]
    return token

# 시작 시간
print("프로그램을 시작합니다.")
start_time = time.time()


options = webdriver.ChromeOptions()
# 자기 크롬으로
# user_data = _get_secrets('Chrome')
# options.add_argument(f"user-data-dir={user_data}")

# options.add_argument("headless")
options.add_experimental_option("excludeSwitches", ["enable-logging"])
options.add_argument("disable-gpu")
options.add_experimental_option('useAutomationExtension', False)

driver = webdriver.Chrome(options=options)

driver.implicitly_wait(8)
driver.maximize_window()

# 로그인 페이지로 이동
driver.get("http://dealer.okay-rent.co.kr/auth/login")
WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.XPATH, '//*[@id="basicform"]/input[1]')))

def custom_sleep(min=3, max=5):
    time.sleep(random.uniform(min, max))

try : 
    # 아이디와 비밀번호 입력 받기
    input_username = get_secrets('ID')
    input_password = get_secrets('PW')

    # 아이디와 비밀번호 입력 필드 찾기
    username = driver.find_element(By.XPATH, '//*[@id="basicform"]/input[1]')
    password = driver.find_element(By.XPATH, '//*[@id="basicform"]/input[2]')

    # 입력 받은 아이디와 비밀번호를 입력 필드에 전송
    username.send_keys(input_username)
    custom_sleep(1, 2)  # 잠시 대기

    password.send_keys(input_password)
    custom_sleep(1, 2)  # 잠시 대기

    login_button = driver.find_element(By.XPATH, '//*[@id="basicform"]/button')
    login_button.click()
    custom_sleep(1, 3)

    # 메인 페이지로 이동
    driver.get("http://dealer.okay-rent.co.kr/consult/open")
    WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.XPATH, '//*[@id="dealer"]/div[3]/div')))
except :
    
    print("아이디와 비밀번호 오류 또는 인터넷 연결 오류입니다. 아무 키나 눌러주세요.")
    input()  # 사용자가 아무 키나 누를 때까지 대기
    driver.quit()  # 드라이버를 종료합니다
    exit()  # 프로그램을 종료합니다

car_name_list = []
car_how_list = []
car_period_list = []
car_user_name_list = []
car_user_phone_list = []

print("로그인 완료되었습니다.")
os.system('cls')
print("크롤링 시작합니다.")

# 엑셀 파일 생성
wb = Workbook()
ws = wb.active

# 헤더 추가
ws.append(['차량이름', '이용방법', '기간', '이름', '번호'])

# 열 너비 조정
for col in ['A', 'B', 'C', 'D', 'E']:
    ws.column_dimensions[col].width = 30

now_page = 1
max_page = 100
now = datetime.now().strftime('%Y-%m-%d')
try :
    while now_page <= max_page:
        print(f'{now_page}페이지 크롤링 중 입니다.')
        car_count = driver.find_elements(By.XPATH, '//*[@id="dealer"]/div[3]/div')
        car_name_list = []
        car_how_list = []
        car_period_list = []
        car_user_name_list = []
        car_user_phone_list = []
        for i in range(1, len(car_count), 2):
            name_number = 0
            car_how_number = 0
            car_period_number = 0

            # 위부터 자세히보기 클릭해서 안으로 들어가기
            detail_button_xpath = f'//*[@id="dealer"]/div[3]/div[{i}]/div[4]/a[1]' if len(driver.find_elements(By.XPATH, f'//*[@id="dealer"]/div[3]/div[{i}]/div')) == 4 else f'//*[@id="dealer"]/div[3]/div[{i}]/div[3]/a[1]'
            WebDriverWait(driver, 10).until(EC.element_to_be_clickable((By.XPATH, detail_button_xpath))).click()


            # 차량이름 가져오기
            car_name = driver.find_element(By.XPATH, '//*[@id="dealer"]/div[1]/div/div[3]').text
            car_name_list.append(car_name)


            # 이용방법, 기간
            get_car_info = driver.find_elements(By.XPATH, '//*[@id="dealer"]/div[1]/div/div[5]/ul[1]/li/div[1]')
            for j,temp in enumerate(get_car_info):
                if temp.text == '이용방법':
                    car_how_number = j + 1
                elif temp.text == '이용기간':
                    car_period_number = j + 1

            # 이용방법
            try :
                car_how = driver.find_element(By.XPATH, f'//*[@id="dealer"]/div[1]/div/div[5]/ul[1]/li[{car_how_number}]/div[2]').text
                car_how_list.append(car_how)
            except :
                car_how_list.append('이용방법이 누락되어 있습니다.')
            
            #기간
            try :
                car_period = driver.find_element(By.XPATH, f'//*[@id="dealer"]/div[1]/div/div[5]/ul[1]/li[{car_period_number}]/div[2]').text
                car_period_list.append(car_period)
            except :
                car_period_list.append('기간이 누락되어 있습니다.')


            # 이름, 번호 가져오기
            get_name_number = driver.find_elements(By.XPATH, '//*[@id="dealer"]/div[1]/div/div[5]/ul[2]/li/div[1]')
            for m,temp in enumerate(get_name_number):
                if temp.text == '성함(연락처)':
                    name_number = m + 1
                    break

            if name_number == 0:
                car_user_name_and_phone = driver.find_element(By.XPATH, '//*[@id="dealer"]/div[1]/div/div[5]/ul[2]/li/div[2]').text
            else :
                car_user_name_and_phone = driver.find_element(By.XPATH, f'//*[@id="dealer"]/div[1]/div/div[5]/ul[2]/li[{name_number}]/div[2]').text
            
            #이름 번호 분리
            if len(car_user_name_and_phone.split(' ')) > 2:
                user_name, user_phone = car_user_name_and_phone.split(' ')[:-1], car_user_name_and_phone.split(' ')[-1]
                user_name = ' '.join(user_name)
            else :
                user_name, user_phone = car_user_name_and_phone.split(' ')
            
            #user_phone에 "(" ")"제거
            user_phone = user_phone.replace('(', '').replace(')', '')
            

            car_user_name_list.append(user_name)
            car_user_phone_list.append(user_phone)
            
            # 뒤로
            driver.back()
            custom_sleep(2,3)


        print(f'{now_page}페이지 크롤링 완료')
        print(f'{now_page}페이지 저장중 입니다.')

        # 데이터 저장
        for i in range(len(car_name_list)):
            ws.append([
                car_name_list[i], 
                car_how_list[i], 
                car_period_list[i], 
                car_user_name_list[i], 
                car_user_phone_list[i]
            ])

        # 파일 저장
        filename = f'{now}차량정보.xlsx'
        wb.save(filename)
        print(f'{now_page}페이지 저장완료 되었습니다.')
        # 콘솔 초기화
        os.system('cls')


        # 다음 페이지로 넘어가기
        pages = driver.find_elements(By.XPATH, '//*[@id="dealer"]/div[4]/div/ol/li')
        if now_page >= int(pages[-1].text):
            break
        if now_page == max_page:
            break
        for p in pages:
            if int(p.text) > now_page:
                p.click()
                now_page += 1
                WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.XPATH, '//*[@id="dealer"]/div[3]/div')))
                break

    print("크롤링 완료되었습니다.")

    # 드라이버 종료
    driver.quit()
    end_time = time.time()

    # 경과 시간 계산 (초 단위)
    elapsed_seconds = end_time - start_time

    # 시간, 분, 초로 변환
    hours = int(elapsed_seconds // 3600)
    minutes = int((elapsed_seconds % 3600) // 60)
    seconds = int(elapsed_seconds % 60)

    # 포맷에 맞게 출력
    formatted_time = f"{hours}시간 {minutes}분 {seconds}초 걸렸습니다."
    print(formatted_time)
except Exception as e:
    print(f"{now_page}페이지에서 {e} 오류로 멈췄습니다. 아무 키나 눌러주세요.")
    input()  # 사용자가 아무 키나 누를 때까지 대기
    driver.quit()
    exit()

print(f"{now_page}페이지까지 크롤링했습니다. 아무 키나 눌러주세요.")
input()  # 사용자가 아무 키나 누를 때까지 대기