import re
import os
import json
import time
import random

def _custom_sleep(min=1, max=2.5):
    time.sleep(random.uniform(min, max))

def _get_secrets(name, file_name='user.json'):
    with open(file_name, 'r', encoding='utf-8') as f:
        token = json.load(f)[name]
    return token


def message_box(title, text):
    os.system(f'msg * "{title}" "{text}"')

def clean_text(text):
    # 파일 이름에 사용할 수 없는 문자 제거
    text = re.sub(r'[\\\/\?\*\[\]\:\<\>\|"]+', '', text)
    # 이모지 및 기타 유니코드 문자 제거
    text = re.sub(r'[^\w\s]', '', text)
    return text


def get_text(soup, class_name):
    element = soup.find('span', {'class': class_name})
    return element.text if element is not None else ""