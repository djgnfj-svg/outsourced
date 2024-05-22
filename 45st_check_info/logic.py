import requests

from selenium import webdriver

from mydriver import _driver_init
from utils import _custom_sleep

def _main_logic(url):
    rtn = []
    headers = {
        'User-Agent': 'Mozilla/5.0 (Linux; Android 6.0; Nexus 5 Build/MRA58N) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/58.0.3029.110 Mobile Safari/537.36'
    }
    cookies = {
        'name': 'value'
    }
    port_num = ['80','81','82','83','84','85','86','88','89','90','91','92','93','94','96']
    url = url.replace("http://", "").replace("https://", "").replace("/", "").replace(" ", "").replace("INFO", "").replace("/", "").replace("\n", "")
    for i in port_num:
        full_url = f'http://{url}:{i}/INFO'
        try:
            response = requests.get(full_url, headers=headers, cookies=cookies, timeout=5)
            _custom_sleep(0.3,1.1)
            data = response.json()
            mining = data['data']['mining']
            last_block_height = data['data']['last_block']['height']
            rtn.append([i, "열림", mining, last_block_height])
        except requests.exceptions.RequestException as e:
            rtn.append([i, "닫힘", None, None])
    return rtn