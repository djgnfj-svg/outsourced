import json
import time
import random

import openpyxl


# url 분류
def _custom_sleep(min=1, max=2.5):
    time.sleep(random.uniform(min, max))

def _get_delay(name):
    with open('delay.json', 'r', encoding='utf-8') as f:
        delay = json.load(f)[name]
    return int(delay)
def _get_secrets(name):
    with open('user.json', 'r', encoding='utf-8') as f:
        token = json.load(f)[name]
    return token

def _url_classification(url_file_name, tap_name:str, keyword:str) -> list:
    urls = []
    # 엑셀 파일에서 해당 탭 가져오기
    wb = openpyxl.load_workbook(url_file_name)
    try :
        ws = wb[tap_name]
    except:
        return []
    for row in ws.iter_rows(min_row=1, max_row=ws.max_row, min_col=1, max_col=1):
        for cell in row:
            if cell.value is not None and keyword in cell.value:
                urls.append(cell.value)
    wb.close()
    return urls

def urls_classification(url_file_name:str, tap_name:str, keyword:str) -> list:
    urls = _url_classification(url_file_name, tap_name, keyword)
    urls = list(filter(None, urls))
    if len(urls) == 0:
        return []
    return urls

import pandas as pd
import numpy as np

def urls_remove(tap_name:str, keyword:str):
    # Excel 파일 로드
    df = pd.read_excel('links.xlsx', sheet_name=tap_name)
    
    # keyword가 포함된 셀을 찾아서 None으로 설정
    df.loc[df[df.columns[0]].astype(str).str.contains(keyword), df.columns[0]] = np.nan
    
    # Excel 파일 저장
    with pd.ExcelWriter('links.xlsx', mode='a', if_sheet_exists='replace') as writer:
        df.to_excel(writer, sheet_name=tap_name, index=False)