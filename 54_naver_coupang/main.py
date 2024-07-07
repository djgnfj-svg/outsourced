import re
import os
import json
import time
import random
import openpyxl

import requests
from selenium import webdriver
from selenium.webdriver.common.by import By
from bs4 import BeautifulSoup


def _style_excel(ws):
    for row in ws.iter_rows(min_row=2, max_row=ws.max_row, min_col=2, max_col=3):
        for cell in row:
            cell.hyperlink = cell.value
            cell.style = "Hyperlink"
    for row in ws.iter_rows(min_row=1, max_row=ws.max_row):
        for cell in row:
            cell.border = openpyxl.styles.Border(left=openpyxl.styles.Side(style='thin'), right=openpyxl.styles.Side(style='thin'), top=openpyxl.styles.Side(style='thin'), bottom=openpyxl.styles.Side(style='thin'))
    ws.auto_filter.ref = ws.dimensions
    ws.auto_filter.add_filter_column(0, ["1", "2", "3", "4", "5", "6", "7", "8", "9", "10"])
    ws.auto_filter.add_sort_condition("A2:A1000")

def _save_excel(result, file_root='./',file_name='result', tap_name='결과', date=True, row:list=None, isrow=True):
    if date:
        file_name = file_name + "_" + time.strftime("%Y%m%d_%H%M")
    if ".xlsx" not in file_name:
        file_name += '.xlsx'

    try:
        wb = openpyxl.load_workbook(file_root + file_name)
    except FileNotFoundError:
        wb = openpyxl.Workbook()

    if tap_name not in wb.sheetnames:
        ws = wb.create_sheet(tap_name)
        if 'Sheet' in wb.sheetnames:
            wb.remove(wb['Sheet'])
    else:
        ws = wb[tap_name]

    if isrow:
        if row is not None:
            ws.append(row)
        else :
            ws.append(['썸네일', '상품명', '등록일', '리뷰갯수', '베스트 + 신상'])

    for r in result:
        ws.append(r)
    
    # _style_excel(ws)
    wb.save(f'{file_root + file_name}')
    wb.close()

def _custom_sleep(min=1, max=2.5):
    time.sleep(random.uniform(min, max))

def clean_text(text):
    return re.sub(r'[\\\/\?\*\[\]]+', '', text)

def get_text(soup, class_name):
    element = soup.find('span', {'class': class_name})
    return element.text if element is not None else ""

def _driver_init(headless=False):
    options = webdriver.ChromeOptions()   
    # 브라우저 숨기기
    if headless:
        options.add_argument("headless")

    # 기타 옵션
    options.add_argument("disable-gpu")
    options.add_experimental_option('useAutomationExtension', False)
    options.add_experimental_option("excludeSwitches", ["enable-logging"])

    driver = webdriver.Chrome(options=options)
    driver.implicitly_wait(8)
    driver.maximize_window()
    _custom_sleep()
    return driver

def coupang_logic(keyword:str, sort_options, max_pages:int):
    rtn = []
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/58.0.3029.110 Safari/537.3',
        'Accept-Language': 'ko-KR,ko;q=0.9,en-US;q=0.8,en;q=0.7'

    }

    sorter_map = {
        '쿠팡랭킹': 'scoreDesc',
        '신상품': 'latestAsc',
        '판매량': 'saleCountDesc'
    }

    for sort in sort_options:
        sort_code = sorter_map.get(sort, None)
        if sort_code is None:
            continue
        for page in range(1, max_pages + 1):
            phone = ''
            name = ''
            store = ''
            title = ''

            response = requests.get(f'https://www.coupang.com/np/search?q={keyword}&channel=recent&page={page}&sorter={sort_code}', headers=headers)
            _custom_sleep(5,10)
            soup = BeautifulSoup(response.text, 'html.parser')
            links = soup.find_all('li', {'class': 'search-product'})
            for link in links:
                print(f'\r 쿠팡 크롤링을 시작합니다. {page}페이지 {sort}으로 정렬 {links.index(link)+1}개 진행중', end='')
                if link.find('span', {'class': 'ad-badge-text'}) is not None:
                    continue
                _coupang_url = link.find('a')['href']
                id = _coupang_url.split('?')[0].split('/')[-1]
                qurelist = _coupang_url.split('?')[1].split('&')
                for q in qurelist:
                    if 'itemId' in q:
                        item_id = q.split('=')[1]
                    elif 'vendorItemId' in q:
                        vendor_item_id = q.split('=')[1]
                response2 = requests.get(f'https://www.coupang.com/vp/products/{id}/items/{item_id}/vendoritems/{vendor_item_id}', headers=headers)
                _custom_sleep(5,10)
                data = response2.json()

                # 필요한 정보 추출
                title = data['essentials'][0]['description']

                vendor_info = data['returnPolicyVo']['sellerDetailInfo']
                store = vendor_info['vendorName']
                phone = vendor_info['repPhoneNum']
                name = vendor_info['repPersonName']

                rtn.append([title, store, name, phone, sort, page, f'https://www.coupang.com{_coupang_url}'])
    return rtn

def naver_logic(driver: webdriver.Chrome, keyword:str, sort_options, max_pages:int, file_name:str):
    rtn = []
    
    sorted_map = {
        '네이버 랭킹': 'rel',
        '최신순': 'date',
        '리뷰많은순': 'review'
    }

    for sort in sort_options:
        sort_code = sorted_map.get(sort, None)
        if sort_code is None:
            continue
        for page in range(1, max_pages + 1):
            url = f'https://search.shopping.naver.com/search/all?adQuery={keyword}&origQuery={keyword}&pagingIndex={page}&pagingSize=40&productSet=total&query={keyword}&sort={sort_code}&timestamp=&viewType=list'
            headers = {
                'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/58.0.3029.110 Safari/537.3',
                'Accept-Language': 'ko-KR,ko;q=0.9,en-US;q=0.8,en;q=0.7,ja;q=0.6,uz;q=0.5,zh-CN;q=0.4,zh;q=0.3',
                
            }
            driver.get(url)
            html = driver.page_source
            _custom_sleep(5,10)
            soup = BeautifulSoup(html, 'html.parser')
            temp = soup.find('script', id='__NEXT_DATA__')
            data = json.loads(temp.string)
            smart_url = []
            update_at = []
            titles = []
            for i in data['props']['pageProps']['initialState']['products']['list']:
                #이게 없으면 광고임
                try:
                    i['item']['mallPcUrl']
                except:
                    continue

                if '과일' not in i['item']['category3Name']:
                    continue

                if 'smartstore' in i['item']['mallPcUrl'] and i['item']['mallPcUrl'] not in smart_url:
                    if i['item']['productTitle'] is None:
                        titles.append('없음')
                    else :
                        titles.append(i['item']['productTitle'])
                    if i['item']['openDate'] is None:
                        update_at.append('없음')
                    else :
                        smart_url.append(i['item']['mallPcUrl'])
                    if i['item']['openDate'] is None:
                        update_at.append('없음')
                    else :
                        update_at.append(i['item']['openDate'])

            headers = {
                'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/58.0.3029.110 Safari/537.3',
                'Accept-Language': 'ko-KR,ko;q=0.9,en-US;q=0.8,en;q=0.7,ja;q=0.6,uz;q=0.5,zh-CN;q=0.4,zh;q=0.3',
                'Referer' : 'https://smartstore.naver.com/have-a-goodday/profile'
            }
            count = 0
            for s, u, t in zip(smart_url, update_at, titles):
                count += 1
                print(f'\r{page}페이지 {sort}으로 정렬 {count}개 진행중', end='')
                response2 = requests.get(s + "/profile?cp=1", headers=headers)
                _custom_sleep(30,60)
                if response2.status_code != 200:
                    print('너무많은 요청으로 서버가 응답하지 않습니다. 지금까지의 내역을 저장하고 5~10분 후 다시 시도합니다.')
                    _custom_sleep(300, 600)
                    _save_excel(rtn, file_name=file_name, date=False, row=['상품명', '등록일', '대표성함', '스토어이름', '스토어주소', '알림받기수', '스토어등급', '정렬', '페이지'])
                    continue
                soup = BeautifulSoup(response2.text, 'html.parser')
                # 상품등록제목,등록날짜 & 사업자정보(대표성함, 스토어이름, 스토어주소, 알림받기수, 스토어등급) 
                name = ''
                store = ''
                address = ''
                alram = ''
                grade = ''
                name_store = soup.find_all('dd', {'class': '_2PXb_kpdRh'})
                name = name_store[0].text
                store = name_store[1].text
                address = s
                alram = soup.find('div', {'class': '_3KDc7jvaa-'})
                if alram is None:
                    alram = '없음'
                else:
                    alram = re.sub("[^0-9]", "", soup.find('div', {'class': '_3KDc7jvaa-'}).text.split(' ')[-1])
                grade = soup.find_all('span', {'class': '_3CfLtIh1fI'})
                if len(grade) == 0:
                    grade = '없음'
                else:
                    grade = grade[0].text
                rtn.append([t, u, name, store, address, alram, grade, sort, page])
    return rtn

def _main_logic():
    keyword = input('검색어를 입력하세요: ')
    site_choice = input('네이버와 쿠팡 중 어느 사이트에서 검색하시겠습니까? (네이버/쿠팡/둘다): ').strip().lower()
    sort_options_input = input('정렬 기준을 입력하세요 (쿠팡: 쿠팡랭킹, 신상품, 판매량 / 네이버: 네이버 랭킹, 최신순, 리뷰많은순) (콤마로 구분): ').strip()
    sort_options = [sort.strip() for sort in sort_options_input.split(',')]
    max_pages = int(input('몇 페이지까지 검색하시겠습니까?: ').strip())

    if site_choice in ['쿠팡', '둘다']:
        coupang_rtn = coupang_logic(keyword, sort_options, max_pages)
        _save_excel(coupang_rtn, file_name="쿠팡_" + keyword, tap_name='쿠팡', date=True, row=['상품명', '스토어', '대표성함', '전화번호', '정렬', '페이지', '링크'])
        print("\n쿠팡이 완료되었습니다.")

    if site_choice in ['네이버', '둘다']:
        driver = _driver_init()
        naver_file_name = f'네이버_{keyword}_{time.strftime("%Y%m%d_%H%M")}'
        naver_rtn = naver_logic(driver, keyword, sort_options, max_pages, naver_file_name)
        driver.quit()
        _save_excel(naver_rtn, file_name=naver_file_name, date=False, row=['상품명', '등록일', '대표성함', '스토어이름', '스토어주소', '알림받기수', '스토어등급', '정렬', '페이지'])
        print("\n네이버가 완료되었습니다.")

def main():
    try :
        _main_logic()
    except Exception as e:
        with open('error.log', 'w') as f:
            f.write(str(e))
if __name__ == "__main__":
    main()

# 실행파일 만들기
# pyinstaller --onefile main.py
