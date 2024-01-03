import markdown

from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from functions.AI_api.write_ai_api import get_AI_summary_news
from functions.Crolling.get_news import get_news
from functions.Fix_news.AI_news_fix import fix_news

from functions.Trands.get_trands import get_Trands
from functions.Write.auto_upload import auto_upload

if __name__ == "__main__":
    # 환경변수
    trand_count = 1
    news_count = 3
    countries = ['KR']

    '''
    국가별 진행 그래서 총 3번 진행한다.
    국가별 기사를 가져와서 번역하는거임
    그래서 KR일 경우 한국소식을 가져와서 한국어, 일본어, 영어로 번역해 업로드
    '''
    for country in countries:
        # 0. 기본 크롬 설정
        # option = Options()
        # driver = webdriver.Chrome(options=option)
        
        # # 1. 기사 주제가져오기
        # trands = get_Trands(trand_count, country, driver)
        
        # # 2. 기사 내용가져오기
        # titles, contents, file_name = get_news(news_count, trands, country, driver)
        # driver.quit()

        # 3. 기사 내용 AI에 넣어 글작성하기
        file_name = "2023.12.08_KR_news.txt"
        main_title, main_content = get_AI_summary_news(country, file_name)

        # 4. 뉴스 번역하기

        # 5. AI의 결과를 업로드하기 좋은 형태로 바꾸기
        title, content = fix_news(main_title, main_content)
        # 6. 자동으로 업로드
        option = Options()
        user_data = r"C:\Users\djgnf\AppData\Local\Google\Chrome\User Data"
        option.add_argument(f"user-data-dir={user_data}")
        driver = webdriver.Chrome(options=option)

        auto_upload(title, content, driver)
        driver.quit()
