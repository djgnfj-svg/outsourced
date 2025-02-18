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
    pattern = r'[^\w\s가-힣]'
    cleaned_text = re.sub(pattern, '', text)
    return cleaned_text


def get_text(soup, class_name):
    element = soup.find('span', {'class': class_name})
    return element.text if element is not None else ""