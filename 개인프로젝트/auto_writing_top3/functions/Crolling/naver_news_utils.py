import requests

from urllib.parse import urlparse
from bs4 import BeautifulSoup


def get_title_content(driver):
    # entertainment, politics, sports 포함여부 확인

    netloc = urlparse(driver.current_url).netloc
    news_kind = netloc.split('.')[0]

    response = requests.get(driver.current_url)
    html = response.text
    soup = BeautifulSoup(html, 'html.parser')
    
    if news_kind == 'sports':
        title = soup.find('h4', {'class': 'title'})
        content_id = 'newsEndContents'
    elif news_kind == 'entertain': # 연예
        title = soup.find('h2', {'class' : 'end_tit'})
        content_id = 'articeBody' #바꿔야됨
    elif news_kind == 'n': #정치 등등
        title = soup.find('div', {'class': 'media_end_head_title'})
        content_id = 'newsct_article' #바꿔야됨
    else:
        print('뉴스 종류가 없습니다.')
        return None, None

    content = soup.find('div', {'id': content_id})

    for unwanted in content.findAll('p'):
        unwanted.decompose()

    for unwanted in content.findAll('div'):
        unwanted.decompose()
    
    title = title.text.replace('\n', '')
    content = content.text.replace('\n', '')
    return title, content