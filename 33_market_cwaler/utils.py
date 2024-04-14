import json
import time
import random

import openpyxl


# url 분류
def _custom_sleep(min=1, max=2.5):
    time.sleep(random.uniform(min, max))

def _get_secrets(name):
    with open('user.json', 'r', encoding='utf-8') as f:
        token = json.load(f)[name]
    return token

def _url_classification(tap_name:str, keywrod:str) -> list:
    urls = []
    # 엑셀 파일에서 해당 탭 가져오기
    wb = openpyxl.load_workbook('links.xlsx')
    ws = wb[tap_name]
    for row in ws.iter_rows(min_row=2, max_row=ws.max_row, min_col=1, max_col=1):
        for cell in row:
            urls.append(cell.value)
    wb.close()
    return urls

def urls_classification(tap_name:str, keywrod:str) -> list:
    abc_urls = _url_classification(tap_name, keywrod)
    abc_urls = list(filter(None, abc_urls))
    if len(abc_urls) == 0:
        return []
    return abc_urls

def urls_remove(tap_name:str, keywrod:str):
    wb = openpyxl.load_workbook('links.xlsx')
    ws = wb[tap_name]
    for row in ws.iter_rows(min_row=2, max_row=ws.max_row, min_col=1, max_col=1):
        for cell in row:
            if cell.value == keywrod:
                ws.delete_rows(cell.row)
                break
    wb.save('links.xlsx')
    wb.close()