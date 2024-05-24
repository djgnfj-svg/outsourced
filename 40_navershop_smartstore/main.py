#셀레니움  기본시작
'''
python -m venv venv
venv\Scripts\activate
pip install openpyxl requests beautifulsoup4 pyinstaller pandas pillow
'''
# 셀레니움 기본 드리이버 초기화
from datetime import datetime

import os
import time
import json
import random
import openpyxl
import requests
import pandas as pd

from io import BytesIO
from bs4 import BeautifulSoup
from PIL import Image as PILImage
from openpyxl.drawing.image import Image as OpenpyxlImage
from openpyxl.styles import Alignment

# 커스텀 함수
def _custom_sleep(min=1, max=2.5):
    time.sleep(random.uniform(min, max))

def _get_secrets(name, file_name='user.json'):
    with open(file_name, 'r', encoding='utf-8') as f:
        token = json.load(f)[name]
    return token

# 엑셀저장
def _save_excel(result, file_name='result.xlsx', tap_name=None):
    def download_image(url):
        headers = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) \
                AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'}
        try:
            response = requests.get(url, headers=headers, timeout=5)
        except requests.Timeout:
            return None
        except requests.exceptions.InvalidURL:
            return None
        except Exception as e:
            print(e)
            return None
        if response.status_code == 200:
            img = PILImage.open(BytesIO(response.content))
            img = img.resize((140, 140))
            return img
        else:
            return None
    def get_col_width_row_height(img_width, img_height):
        col_width = img_width*63.2/504.19    
        row_height = img_height*225.35/298.96    
        return (col_width, row_height)
    
    def set_row_heights(sheet, height):
        for row in sheet.iter_rows():
            row_number = row[0].row
            sheet.row_dimensions[row_number].height = height
            sheet.row_dimensions[row_number].wrap_text = True
    file_root = './'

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

    new_result = []
    for r in result:
        print(f"\r이미지 다운로드 : {result.index(r)+1}/{len(result)}", end="")
        img_link = r[0]
        img = download_image(img_link)
        new_result.append([img, *r[1:]])
    
    df = pd.DataFrame(new_result, columns=['img', 'name', 'link', 'date', 'review', 'best'])
    ws.append(['썸네일', '상품명', '링크', '등록일', '리뷰갯수', '베스트 + 신상'])

    total_row = len(df)
    for index, row in df.iterrows():
        img = row['img']
        img_path = f"temp_img_{index}.png"
        if img is not None:
            img.save(img_path)
            img = OpenpyxlImage(img_path)
            ws.add_image(img, f'A{index+2}')
        else:
            pass
        ws.append([""] + row[1:].tolist())

    for cell in ws['A']: 
        cell.alignment = cell.alignment.copy(horizontal='center', vertical='center', wrap_text=True)
    for cell in ws['B']:
        cell.alignment = cell.alignment.copy(horizontal='center', vertical='center', wrap_text=True)
    for cell in ws['C']:
        cell.alignment = cell.alignment.copy(horizontal='center', vertical='center', wrap_text=True)
    for cell in ws['D']:
        cell.alignment = cell.alignment.copy(horizontal='center', vertical='center', wrap_text=True)
    for cell in ws['E']:
        cell.alignment = cell.alignment.copy(horizontal='center', vertical='center', wrap_text=True)
    for cell in ws['F']:
        cell.alignment = cell.alignment.copy(horizontal='center', vertical='center', wrap_text=True)
    for cell in ws['G']:
        cell.alignment = cell.alignment.copy(horizontal='center', vertical='center', wrap_text=True)
    col_width, row_height = get_col_width_row_height(img.width, img.height)
    ws.column_dimensions['A'].width = col_width
    ws.column_dimensions['B'].width = 30
    ws.column_dimensions['C'].width = 20
    ws.column_dimensions['D'].width = 20
    ws.column_dimensions['E'].width = 15
    ws.column_dimensions['F'].width = 15
    set_row_heights(ws, row_height)
    ws.row_dimensions[1].height = 15
    for row in ws.iter_rows(min_row=2, max_row=ws.max_row, min_col=3, max_col=3):
        for cell in row:
            cell.hyperlink = cell.value
            cell.style = "Hyperlink"
            cell.alignment = Alignment(horizontal='center', vertical='center')

    wb.save(f'{file_root + time.strftime("%Y%m%d_%H%M") + "_" + file_name}')
    for index in range(len(df)):
        try :
            os.remove(f"temp_img_{index}.png")
        except :
            pass
    # _style_excel(ws)

def _main_logic():
    # keywords.xlsx 파일을 읽어서 키워드 리스트를 만든다.
    wb = openpyxl.load_workbook('keywords.xlsx')
    ws = wb.active
    keywords = []

    for r in ws.iter_rows(min_row=2, max_row=ws.max_row, min_col=1, max_col=1, values_only=True):
        keywords.append(r[0])



    rtn = []
    finished_url = []
    count = 1
    for keyword in keywords:
        print(f"\r검색 완료 : {count}/{len(keywords)}", end="")
        count += 1
        if keyword is None:
            continue
        url = f'https://search.shopping.naver.com/search/all?adQuery={keyword}&origQuery={keyword}&pagingIndex=1&pagingSize=40&productSet=overseas&query={keyword}&sort=rel&timestamp=&viewType=list'

        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/58.0.3029.110 Safari/537.3'
        }
        response = requests.get(url, headers=headers)
        html = response.text
        soup = BeautifulSoup(html, 'html.parser')
        temp = soup.find('script', id='__NEXT_DATA__')
        if temp is None:
            continue
        data = json.loads(temp.string)
        smart_url = []
        for i in data['props']['pageProps']['initialState']['products']['list']:
            try:
                if 'smartstore' in i['item']['mallPcUrl'] and i['item']['mallPcUrl'] not in smart_url:
                    smart_url.append(i['item']['mallPcUrl'])
            except:
                pass
        
        for s in smart_url:
            if s in finished_url:
                continue
            page_name = s.split('/')[-1]
            response = requests.get("https://smartstore.naver.com/" + page_name + "/category/ALL?cp=1", headers=headers)
            html = response.text
            soup = BeautifulSoup(html, 'html.parser')
            product = soup.find_all('li', class_='flu7YgFW2k _2v9tkJjlmr V_RECT _3VScPFOEvF')
            for p in product:
                if p is None:
                    break
                # 썸네일, 상품명, 등록일, 리뷰갯수, base여부
                best = p.find('span', class_='_2PwJHZkTcD')
                if best is not None:
                    best = 'Best'
                else :
                    continue
                
                try:
                    thumb = p.find('img')['src']
                except:
                    continue
                name = p.find('strong', class_='_26YxgX-Nu5').text
                link = "https://smartstore.naver.com" + p.find('a')['href']
                
                date = thumb.split('.net/')[1].split('_')[0]
                date = datetime.strptime(date, '%Y%m%d').strftime('%Y-%m-%d')
                
                review = p.find('div', class_='_1GFEfXrfT_')
                if review is not None:
                    review = review.text.split('리뷰')[1].replace(' ', '')
                else :
                    review = '0'
                new = p.find('span', class_='_2Ngqhufxxc')
                if new is not None:
                    new = ' + New'
                else :
                    new = ''
                rtn.append([thumb, name, link, date, review, f"{best}{new}"])
        finished_url += smart_url

    return rtn

def main():
    _custom_sleep()
    rtn = _main_logic()
    os.system('cls')
    _save_excel(rtn)
if __name__ == "__main__":
    main()


# 실행파일 만들기
# pyinstaller --onefile main.py