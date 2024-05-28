import requests

def fetch(url, proxies):
    # HTTP GET 요청 보내기
    response = requests.get(url, proxies=proxies)
    # response = requests.get(url)
    
    # 응답 상태 코드 및 콘텐츠 출력
    print("Status:", response.status_code)
    print("Content-type:", response.headers['Content-Type'])
    print("Body:", response.text)

proxy_url = 'http://185.251.45.202'  # 사용할 프록시 서버 URL
proxies = {
    'http': proxy_url,
    'https': proxy_url,
}

target_url = 'https://naver.com'  # 요청을 보낼 대상 URL

fetch(target_url, proxies)
