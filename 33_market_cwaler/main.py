#셀레니움  기본시작
'''
새폴더 만들기
cd 새폴더
python -m venv venv
venv\Scripts\activate
pip install openpyxl selenium requests beautifulsoup4 pyinstaller
'''


import time
from drvier_utils import _driver_init
from markets.ABCMart import ABCMart
from markets.FolderMart import FolderMart
from markets.KassinMart import KassinaMart
from markets.OnTheSpotMart import OnTheSpotMart
from markets.SsgMart import SsgMart
from markets.LotteonMart import LotteonMart
from markets.MusinsaMart import MusinsaMart
from markets.OkmallMart import OkmallMart

def main():
    '''
    1. 엑셀 파일 읽어오기 - etc_url
    2. 링크 분류하기(abc, 폴더, 카시나, 온더스팟, etc)
    3. 
    '''
    file_name = f'./결과모음/결과_{time.strftime("%Y%m%d_%H%M")}.xlsx'
    sold_out_file_name = f'./결과모음/품절_{time.strftime("%Y%m%d_%H%M")}.xlsx'
    error_file_name = f'./결과모음/에러_{time.strftime("%Y%m%d_%H%M")}.xlsx'
    # ABC, 폴더, 카시나, 온더스팟, etc 순서로 진행

    driver = _driver_init()
    # 1차
    ABCMart(file_name, sold_out_file_name, error_file_name, driver)
    FolderMart(file_name, sold_out_file_name, error_file_name, driver)
    KassinaMart(file_name, sold_out_file_name, error_file_name, driver)
    OnTheSpotMart(file_name, sold_out_file_name, error_file_name, driver)
    
    # 2차
    SsgMart(file_name, sold_out_file_name, error_file_name, driver)
    LotteonMart(file_name, sold_out_file_name, error_file_name, driver)
    MusinsaMart(file_name, sold_out_file_name, error_file_name, driver)
    OkmallMart(file_name,sold_out_file_name,  error_file_name, driver)

    #bs4 설명
    '''
    # find
    soup.find('div', id='id')
    soup.find('div', class_='class')
    soup.find('div', class_='class1 class2')
    soup.find('div', class_='class1 class2', id='id')

    # select
    soup.select('div.class')
    soup.select('div.class1.class2')
    soup.select('div.class1.class2#id')

    # find_all
    temp = soup.find_all('div', class_='class')
    for t in temp:
        print(t.text)

    # select_one
    temp = soup.select_one('div.class')
    '''
if __name__ == "__main__":
    main()


# 실행파일 만들기
# pyinstaller --onefile --noconsole main.py