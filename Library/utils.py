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