
import requests

from bs4 import BeautifulSoup

temp = requests.get('https://www.musinsa.com/app/goods/1551193', headers={'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122.0.0.0 Safari/537.36'})


temp = BeautifulSoup(temp.text, 'html.parser')

print(temp.text)