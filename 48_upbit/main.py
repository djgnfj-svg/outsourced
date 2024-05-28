import json
import time
import aiohttp
import asyncio

if __name__ == "__main__":
    url = 'https://api-manager.upbit.com/api/v1/announcements?os=web&page=1&per_page=20&category=trade'
    
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/58.0.3029.110 Safari/537.3'
    }
    
    # proxies = 'http://91.193.100.166'  # Use the appropriate proxy address and port

    async def main():
        async with aiohttp.ClientSession(headers=headers) as session:
            # async with session.get(url, proxy=proxies) as response:
            async with session.get(url) as response:
                html = await response.text()
                # 해당 내용을 출력
                # temp = json.loads(html)
                # for i in range(20):
                #     print(temp['data']['notices'][i]['title'])

    # TODO : 추후 사용하실때 무한 루프로 변경
    # while True:
    for i in range(10):
        start_time = time.time()
        asyncio.run(main())
        end_time = time.time()
        print(f'테스트 결과 {end_time - start_time}초')
