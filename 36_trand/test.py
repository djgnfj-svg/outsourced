import requests
from bs4 import BeautifulSoup
import json
import re

url = 'https://search.shopping.naver.com/search/all?query=%EB%91%91%ED%8B%B0%ED%81%AC'
headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/58.0.3029.110 Safari/537.36'
}

response = requests.get(url, headers=headers)
html = response.text
soup = BeautifulSoup(html, 'html.parser')

script = soup.find('script', id='__NEXT_DATA__')

a = script.text
print(a)
json_data = json.loads(a)

for i in json_data['props']['pageProps']['initialState']['products']['list']:
    print(i['item']['productTitle'])
    print(i['item']['lowPrice'])
    print(i['item']['imageUrl'])
    # print(i['item']['productUrl'])
    print('---------------------------------')