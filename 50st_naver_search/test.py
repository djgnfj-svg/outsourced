from bs4 import BeautifulSoup
import requests
import openpyxl

from utils import _custom_sleep
def get_keywords_ids():
    wb = openpyxl.load_workbook('input.xlsx')
    ws = wb['Sheet1']
    keywords = []
    ids = []

    for row in ws.iter_rows(min_row=2, max_row=ws.max_row, min_col=1, max_col=2, values_only=True):
        if row[0] is not None:
            keywords.append(row[0])
        if row[1] is not None:
            ids.append(row[1])
    wb.close()
    return keywords, ids
keywords, ids = get_keywords_ids()
for keyword in keywords:
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/125.0.0.0 Safari/537.36',
        'Referer': 'http://www.surffing.net/',
        'Accept-Language': 'ko-KR,ko;q=0.9,en-US;q=0.8,en;q=0.7,ja;q=0.6,uz;q=0.5,zh-CN;q=0.4,zh;q=0.3'
        }
    url = f'http://www.surffing.net/keywordSearch?keyword={keyword}'
    response = requests.get(url, headers=headers)
    _custom_sleep(3, 5)
    soup = BeautifulSoup(response.text, 'html.parser')
    a = soup.find_all('td')[1].text.strip()
    print(a)