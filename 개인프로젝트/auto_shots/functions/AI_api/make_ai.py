from openai import OpenAI

from functions.Utils.get_secrets import get_secrets
from Prompt_Script.prompt_str import JP_news_prompt_system, KR_news_prompt_system

def summary_AI(country, news):
    client = OpenAI(
        api_key=get_secrets("OPENAI_API_KEY"),
    )

    if country == 'KR':
        prompt = KR_news_prompt_system
    elif country == 'JP':
        prompt = JP_news_prompt_system

    response = client.chat.completions.create(
        response_format={ "type": "json_object" },
        model='gpt-3.5-turbo-1106',
        messages=[
            {"role": "system", "content": prompt},
            {"role": "user", "content": news},
        ]
    )
    return response.choices[0].message.content
