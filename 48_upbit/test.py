import json
import time
import aiohttp
import asyncio
from bs4 import BeautifulSoup

if __name__ == "__main__":
    url = 'https://api-manager.upbit.com/api/v1/announcements?os=web&page=1&per_page=20&category=trade'
    
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/58.0.3029.110 Safari/537.3'
    }
    
    ids = []
    
    async def content_main(session, id):
        async with session.get(f'https://api-manager.upbit.com/api/v1/announcements/{id}') as response:
            response_text = await response.text()
            temp = json.loads(response_text)
            return temp['data']['body']
    
    proxy_url = 'http://brd-customer-hl_98af469c-zone-datacenter_proxy1:o4kpbct7v9h2@brd.superproxy.io:22225'  # 사용할 프록시 서버 URL
    async def main():
        async with aiohttp.ClientSession(headers=headers) as session:
            async with session.get(url, proxy=proxy_url) as response: # 프록시 서버를 사용할 경우
            # async with session.get(url) as response:
                html = await response.text()
                temp = json.loads(html)
                tasks = []
                for i in range(20):
                    notice_id = temp['data']['notices'][i]['id']
                    if notice_id not in ids:
                        ids.append(notice_id)
                        # 본문 내용을 가져오는 비동기 작업을 추가
                        tasks.append(content_main(session, notice_id))
                
                # 모든 비동기 작업을 병렬로 실행하고 결과를 기다림
                contents = await asyncio.gather(*tasks)
                for content in contents:
                    print(content)  # 본문 내용을 출력하거나 원하는 작업을 수행

    # TODO : 추후 사용하실때 무한 루프로 변경
    # while True:
    for i in range(10):
        start_time = time.time()
        asyncio.run(main())
        end_time = time.time()
        print(f'테스트 결과 {end_time - start_time}초')
