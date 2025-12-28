import logging
from douzero.evaluation.llm_agent.response_factory.response_basemodel import StandardResponse
from zhipuai import ZhipuAI
import csv
import json
import douzero.evaluation.llm_agent.prompt_factory.rule_prompt as rule_prompt


RealCard2EnvCard = {'3': 3, '4': 4, '5': 5, '6': 6, '7': 7,
                    '8': 8, '9': 9, 'T': 10, 'J': 11, 'Q': 12,
                    'K': 13, 'A': 14, '2': 17, 'Little Joker': 20, 'Big Joker': 30,'LittleJoker': 20, 'BigJoker': 30}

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

config = {
    "api_key": "",
    "model": "glm-4-plus"
}

# class StandardResponse(BaseModel):
#     """define the format of the standard response"""
#     game_progress: Optional[str] = Field(validation_alias=AliasChoices('game_progress', 'GameProgress'))
#     landlord_intention: Optional[str] = Field(validation_alias=AliasChoices('landlord_intention', 'LandlordIntention'))
#     landlord_down_intention: Optional[str] = Field(validation_alias=AliasChoices('landlord_down_intention', 'LandlordDownIntention'))
#     landlord_up_intention: Optional[str] = Field(validation_alias=AliasChoices('landlord_up_intention', 'LandlordUpIntention'))
#     own_cards: Optional[str] = Field(validation_alias=AliasChoices('own_cards', 'OwnCards'))
#     recommended_action: Optional[int] = Field(validation_alias=AliasChoices('recommended_action', 'RecommendedAction'))
#     Reasoning: str = Field(validation_alias=AliasChoices('reasoning', 'Reasoning'))
#     Action: Optional[int] = Field(validation_alias=AliasChoices('action', 'Action'))

def llm_respond(messages,best_action_index):
    client = ZhipuAI(api_key=config["api_key"])  # 填写您自己的APIKey
    response = client.chat.completions.create(
        model=config["model"],  # 填写需要调用的模型编码
        messages=messages,
    )
    text = response.choices[0].message.content
    # print(text)
    logging.info(text)
    # text = text.split("###Response")[1]
    data = StandardResponse.model_validate(json_extract(str(text)))
    csv_filename = 'glm_zero_results.csv'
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
    return text,data


def obs2action(obs_prompt):
    _,data = llm_respond(obs_prompt)
    return data.Action