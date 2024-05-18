import re
import os
import json
import time
import random

def _custom_sleep(min=1, max=2.5):
    time.sleep(random.uniform(min, max))


def message_box(title, text):
    os.system(f'msg * "{title}" "{text}"')

def clean_text(text):
    return re.sub(r'[\\\/\?\*\[\]]+', '', text)

def get_text(soup, class_name):
    element = soup.find('span', {'class': class_name})
    return element.text if element is not None else ""