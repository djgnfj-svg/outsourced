import json

from functions.AI_api.make_ai import summary_AI

# 요약 AI
def get_AI_summary_news(country, file_name):
    # 1. 파일을 읽어온다.
    with open(file_name, 'r', encoding='utf-8') as file:
        news = file.read()

    #2. 여러개의 뉴스를 하나의 글로 바꾸는 로직
    info = []
    for i in news.split('------------------------------------------\n'):
        info.append(summary_AI(country, i))
    
    # info를 파일로 기록
    with open('ai_news.txt', 'w', encoding='utf-8') as file:
        file.write(''.join(info))

    #3. 입력할 수 있도록 뉴스를 title과 content로 나눈다.
    # 파일오픈
    
    main_title = "오늘의 뉴스" # 추후에는 날짜 + 국가 넣기
    main_content = []
    for i in info:
        parsed_data = json.loads(i)
        main_content.append([parsed_data["title"], parsed_data["content"]])
    return main_title, main_content