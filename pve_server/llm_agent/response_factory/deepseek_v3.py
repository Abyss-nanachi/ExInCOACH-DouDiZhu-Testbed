import logging
from openai import OpenAI
import csv
import json
from .response_basemodel import StandardResponse

RealCard2EnvCard = {'3': 3, '4': 4, '5': 5, '6': 6, '7': 7,
                    '8': 8, '9': 9, 'T': 10, 'J': 11, 'Q': 12,
                    'K': 13, 'A': 14, '2': 17, 'Little Joker': 20, 'Big Joker': 30, 'LittleJoker': 20, 'BigJoker': 30}


def json_extract(s):
    start_index = s.find('{')
    end_index = s.rfind('}')

    if start_index != -1 and end_index != -1 and start_index < end_index:
        json_str = s[start_index:end_index + 1]
        try:
            json_dict = json.loads(json_str)  # 尝试解析JSON字符串
            return json_dict
        except json.JSONDecodeError:
            logging.error("extracted string is not a valid JSON")
            logging.error(json_str)
            return ""
    else:
        logging.error("no json found")
        return ""


# config = { # 商汤大装置
#     "api_key": "",
#     "model": "DeepSeek-R1",
#     "base_url": "https://api.sensenova.cn/compatible-mode/v1/"
# }

config = {  # 讯飞开放平台
    "api_key": "",
    "model": "xdeepseekv3",
    "base_url": "https://maas-api.cn-huabei-1.xf-yun.com/v1"
}

import httpx

long_timeout_client = httpx.Client(timeout=7200)


def llm_respond(messages, best_action_index):
    client = OpenAI(
        api_key=config["api_key"],
        base_url=config["base_url"],
        max_retries=10,
        http_client=long_timeout_client)

    response = client.chat.completions.create(
        model=config["model"],
        messages=messages,
        top_p=0.7,
        temperature=1.0,
        max_tokens=8192 * 2,
        timeout=20000,
    )
    # print(response)
    text = response.choices[0].message.content
    if text:
        print("-----new response-----")
    # print(text)
    logging.info(text)
    # text = text.split("###Response")[1]
    data = StandardResponse.model_validate(json_extract(str(text)))
    print(data.Action)
    print("开始写入")
    csv_filename = 'v3_results.csv'
    with open(csv_filename, mode='a', newline='', encoding='utf-8') as file:
        writer = csv.writer(file)
        # 写入标题行，如果文件是新的
        if file.tell() == 0:
            writer.writerow(['obs_prompt', 'text', 'data', 'action', 'is_different'])
        # 写入数据
        if best_action_index == data.Action:
            diff = "False"
        else:
            diff = "True"
        writer.writerow([str(messages), text, str(data), data.Action, diff])
    return text, data
def llm_respond_row(messages):
    client = OpenAI(
        api_key=config["api_key"],
        base_url=config["base_url"],
        max_retries=10,
        http_client=long_timeout_client)

    response = client.chat.completions.create(
        model=config["model"],
        messages=messages,
        top_p=0.7,
        temperature=1.0,
        max_tokens=8192 * 2,
        timeout=20000,
    )
    # print(response)
    text = response.choices[0].message.content
    return str(text)

def obs2action(obs_prompt):
    _, data = llm_respond(obs_prompt)
    return data.Action
