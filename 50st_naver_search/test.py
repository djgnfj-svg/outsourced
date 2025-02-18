import time
import hmac
import hashlib
import base64
import requests
import json

# -------------------------------------------------
# 1) 인증 정보 설정
# -------------------------------------------------

# API_KEY = '<YOUR_API_KEY>'
# SECRET_KEY = '<YOUR_SECRET_KEY>'
# CUSTOMER_ID = '<YOUR_CUSTOMER_ID>'

BASE_URL = "https://api.naver.com"
PATH = "/keywordstool"
METHOD = "GET"

def make_signature(timestamp, method, uri, secret_key):
    message = f"{timestamp}.{method}.{uri}"
    signature = hmac.new(secret_key.encode('utf-8'),
                         message.encode('utf-8'),
                         hashlib.sha256).digest()
    return base64.b64encode(signature).decode('utf-8')

def get_search_volumes_by_get(keywords, show_detail=1):
    # 타임스탬프 생성
    timestamp = str(int(time.time() * 1000))
    
    # 시그니처 생성
    signature = make_signature(timestamp, METHOD, PATH, SECRET_KEY)
    
    # 인증 헤더
    headers = {
        "X-Timestamp": timestamp,
        "X-API-KEY": API_KEY,
        "X-Customer": CUSTOMER_ID,
        "X-Signature": signature
    }
    
    # Query 파라미터
    params = {
        "hintKeywords": ",".join(keywords),
        "showDetail": show_detail
        # 필요에 따라 siteId, biztpId, event, month 등 추가
    }
    
    # GET 요청
    url = BASE_URL + PATH
    response = requests.get(url, headers=headers, params=params)

    if response.status_code == 200:
        return response.json()
    else:
        print("Error Code:", response.status_code)
        print("Error Body:", response.text)
        return None

# 테스트 실행
if __name__ == "__main__":
    keywords_to_check = ["파이썬", "자바"]
    response_json = get_search_volumes_by_get(keywords_to_check, show_detail=1)
    if response_json:
        # 응답 예: {"keywordList":[{"relKeyword":"파이썬", ...}, ...]}
        for item in response_json.get("keywordList", []):
            kw = item.get("relKeyword")
            pc = item.get("monthlyPcQcCnt")
            mobile = item.get("monthlyMobileQcCnt")
            print(f"키워드: {kw}, PC:{pc}, Mobile:{mobile}")
