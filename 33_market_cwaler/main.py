#셀레니움  기본시작
'''
새폴더 만들기
cd 새폴더
python -m venv venv
venv\Scripts\activate
pip install openpyxl selenium requests beautifulsoup4 pyinstaller
pip install https://github.com/pyinstaller/pyinstaller/archive/develop.tar.gz
'''


import time
from markets.ABCMart import ABCMart
from markets.FolderMart import FolderMart
from markets.KassinMart import KassinaMart
from markets.OnTheSpotMart import OnTheSpotMart


def main():
    '''
    1. 엑셀 파일 읽어오기 - etc_url
    2. 링크 분류하기(abc, 폴더, 카시나, 온더스팟, etc)
    3. 
    '''
    file_name = f'./결과모음/결과_{time.strftime("%Y%m%d_%H&M&S")}.xlsx'
    # ABC, 폴더, 카시나, 온더스팟, etc 순서로 진행
    ABCMart(file_name)
    FolderMart(file_name)
    KassinaMart(file_name)
    OnTheSpotMart(file_name)
    
    # driver 설명
    '''
    '''

    #bs4 설명
    '''

    html = driver.page_source
    soup = BeautifulSoup(html, 'html.parser')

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