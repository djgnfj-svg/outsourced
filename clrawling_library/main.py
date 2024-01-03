from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from naver_cafe_crawler import naver_cafe_crawler
from naver_news_crawler import get_news
from saramin_crawler import saramin_crawler

from youtube_conment_crawler import youtube_conment_crawler

if __name__ == "__main__":
    video_link = "https://www.youtube.com/watch?v=Ee_P5PHWOnQ&t=406s"

    titles, contents, file_name = get_news(2, ['코로나'])

    for title, content in zip(titles, contents):
        print(title)
        print(content)