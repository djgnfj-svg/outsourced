import time
from selenium import webdriver
from bs4 import BeautifulSoup

def naver_cafe_crawler(url):
    # Selenium 설정
    options = webdriver.ChromeOptions()
    options.add_argument('user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36')

    # ChromeDriver 경로 설정
    driver = webdriver.Chrome(options=options)

    # URL 로드
    driver.get(url)
    time.sleep(5)

    # BeautifulSoup 객체 생성
    soup = BeautifulSoup(driver.page_source, 'html.parser')

    # 네이버 카페 페이지의 구조에 따라 적절한 선택자 수정 필요
    posts = soup.find_all('div', {'class': 'board-list'})

    for post in posts:
        title = post.find('a').text.strip()
        post_url = post.find('a')['href']
        print(f"제목: {title}, URL: {post_url}")

    # 드라이버 종료
    driver.quit()
