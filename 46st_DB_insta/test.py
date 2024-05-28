import time
import mysql.connector
import requests
from bs4 import BeautifulSoup

# 데이터베이스 연결 정보
db_config = {
    'host': '3.39.14.171',
    'user': 'root',
    'password': 'hair_designer_#@#_2024',
    'database': 'hair'
}
headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/58.0.3029.110 Safari/537.3',
    # 'Accept-Language' : 'ko-KR,ko;',
    'Access-Control-Allow-Credentials' : 'true'
}

try:
    # 데이터베이스에 연결
    connection = mysql.connector.connect(**db_config)

    if connection.is_connected():
        print("Database connection successful")
        cursor = connection.cursor()
        # 데이터 조회를 위한 SQL 쿼리
        query = "SELECT uid, instagram_id FROM tb_user"
        cursor.execute(query)
        # 결과 가져오기
        rows = cursor.fetchall()

        # 결과 출력
        rtn = []
        for row in rows:
            if row[1] == "": continue
            print(row[1])
            url = f"https://www.instagram.com/{row[1]}/"
            time.sleep(40)
            response = requests.get(url, headers=headers)
            soup = BeautifulSoup(response.text, 'html.parser')
            meta_tags = soup.find_all('meta')
            if '죄송합니다. 페이지를 사용할 수 없습니다.' in str(soup.text):
                print("존재하지 않는 계정입니다.")
                continue
            for meta in meta_tags:
                print(meta.attrs)
                if 'property' in meta.attrs and meta.attrs['property'] == 'og:description':
                    description = meta.attrs['content']
                    # "40 Posts" 부분만 추출
                    posts_info = description.split('Following, ')[1].split('Posts')[0].strip()
                    rtn.append((row[0], row[1], posts_info))
                    break
            break
        # tb_log 테이블에 데이터 삽입
        
        insert_query = "INSERT INTO tb_log (user_uid, instagram_cnt, blog_cnt) VALUES (%s, %s, %s)"
        for uid, instagram_id, instagram_cnt in rtn:
            cursor.execute(insert_query, (uid, instagram_cnt, 0))

        # 변경 사항 저장
        connection.commit()

        print(rtn)

except mysql.connector.Error as err:
    print(f"Error: {err}")

finally:
    if connection.is_connected():
        cursor.close()
        connection.close()
        print("Database connection closed")
