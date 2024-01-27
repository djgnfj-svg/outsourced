#셀레니움  기본파일

from selenium import webdriver
from selenium.webdriver.common.by import By
import time
import random

# 셀레니움 웹 드라이버 생성
options = webdriver.ChromeOptions()
# options.add_argument('headless')
options.add_experimental_option("excludeSwitches", ["enable-logging"])

driver = webdriver.Chrome(options=options)

# custom_sleep 만들기
def custom_sleep(min=3, max=5):
    time.sleep(random.uniform(min, max))

# 로그인 페이지로 이동
# driver.get(url)
    
# 아이디와 비밀번호 입력
# username = driver.find_element(By.XPATH, '//*[@id="basicform"]/input[1]')
# password = driver.find_element(By.XPATH, '//*[@id="basicform"]/input[2]')
    
# username.send_keys("윤진수")
# custom_sleep()


# XPATH로 찾기
# driver.find_element(By.XPATH, '//*[@id="basicform"]/input[1]')
    
# CSS SELECTOR로 찾기
# driver.find_element(By.CSS_SELECTOR, '#basicform > input:nth-child(1)')
    
#CLASS NAME으로 찾기
# driver.find_element(By.CLASS_NAME, 'form-control')
    

#엑셀로 저장
# import pandas as pd
#
# df = pd.DataFrame({'이름': car_user_name_list,
#                    '전화번호': car_user_phone_list,
#                    '차량이름': car_name_list,
#                    '이용방법': car_how_list,
#                    '기간': car_period_list})
#
# df.to_excel('car_info.xlsx', index=False)

# 엑셀 조정하기
# import openpyxl
#
# wb = openpyxl.load_workbook('car_info.xlsx')
# sheet = wb.active
#
# # 열 너비 조정
# sheet.column_dimensions['A'].width = 20
# sheet.column_dimensions['B'].width = 20
# sheet.column_dimensions['C'].width = 20
# sheet.column_dimensions['D'].width = 20
# sheet.column_dimensions['E'].width = 20


    

# 실행파일로 만들기    
# pyinstaller --onefile --noconsole selenium_base.py
# pyinstaller --onefile --noconsole --icon=icon.ico selenium_base.py
# pyinstaller --onefile --add-binary "chromedriver.exe;." ex.py
    
    
# 디버깅
#pyinstaller --onefile --noconsole --debug=all selenium_base.py