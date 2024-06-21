import time
import mysql.connector
import requests
from bs4 import BeautifulSoup
import random
import csv

def _custom_sleep(min=1, max=2.5):
    time.sleep(random.uniform(min, max))

# 데이터베이스 연결 정보
db_config = {
    'host': '3.39.14.171',
    'user': 'root',
    'password': 'hair_designer_#@#_2024',
    'database': 'hair'
}

headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/58.0.3029.110 Safari/537.3',
    'Accept-Language' : 'ko-KR,ko;',
    'Access-Control-Allow-Credentials' : 'true'
}

def write_data_to_file(data, filename="instagram_data.csv"):
    with open(filename, mode='w', newline='', encoding='utf-8') as file:
        writer = csv.writer(file)
        writer.writerow(['UID', 'Instagram ID', 'Posts'])
        writer.writerows(data)
    print(f"Data written to {filename}")

try:
    # 데이터베이스에 연결
    connection = mysql.connector.connect(**db_config)

    if connection.is_connected():
        cursor = connection.cursor()
        # 데이터 조회를 위한 SQL 쿼리
        query = "SELECT uid, instagram_id, total_instagram_cnt FROM tb_user"
        cursor.execute(query)
        # 결과 가져오기
        rows = cursor.fetchall()

        # 결과 출력
        rtn = []
        count = 1
        for row in rows[13:]:
            print(f"\r{count} / {len(rows)} 완료", end="")
            print(row[1])
            count += 1
            if row[1] == "": continue
            if "insta" in row[1]: continue
            url = f"https://www.instagram.com/{row[1]}/"
            response = requests.get(url, headers=headers)
            soup = BeautifulSoup(response.text, 'html.parser')                
            meta_tags = soup.find_all('meta')
            for meta in meta_tags:
                if 'property' in meta.attrs and meta.attrs['property'] == 'og:description':
                    description = meta.attrs['content']
                    # "40 Posts" 부분만 추출
                    posts_info = description.split('게시물 ')[1].split('개')[0].strip()
                    print(posts_info + "개")
                    current_instagram_cnt = int(posts_info)
                    initial_instagram_cnt = row[2]
                    daily_instagram_cnt = current_instagram_cnt - initial_instagram_cnt

                    if daily_instagram_cnt < 0:
                        daily_instagram_cnt = 0

                    rtn.append((row[0], current_instagram_cnt, daily_instagram_cnt))
                    break
            break
        
        # tb_log 테이블에 데이터 삽입 및 tb_user 테이블 업데이트
        insert_log_query = "INSERT INTO tb_log (user_uid, instagram_cnt, blog_cnt) VALUES (%s, %s, %s)"
        update_user_query = "UPDATE tb_user SET total_instagram_cnt = %s WHERE uid = %s"

        for uid, current_instagram_cnt, daily_instagram_cnt in rtn:
            print(rtn)
            cursor.execute(insert_log_query, (uid, daily_instagram_cnt, 0))
            cursor.execute(update_user_query, (current_instagram_cnt, uid))

        # 변경 사항 저장
        connection.commit()

except mysql.connector.Error as err:
    print(f"Error: {err}")

finally:
    if connection.is_connected():
        cursor.close()
        connection.close()
        print("Database connection closed")


# pyinstaller --onefile insta_crwaler.py