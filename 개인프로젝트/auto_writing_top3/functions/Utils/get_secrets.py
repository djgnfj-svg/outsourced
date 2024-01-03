import json

def get_secrets(name):
    with open('.secrets.json', 'r') as f:
        token = json.load(f)[name]
    return token