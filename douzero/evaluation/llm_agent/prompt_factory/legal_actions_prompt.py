import collections
import json
import numpy as np

EnvCard2RealCard = {3: '3', 4: '4', 5: '5', 6: '6', 7: '7',
                    8: '8', 9: '9', 10: '10', 11: 'J', 12: 'Q',
                    13: 'K', 14: 'A', 17: '2', 20: 'Little Joker', 30: 'Big Joker'}

def list2dict(cards):
    cards_dict = collections.defaultdict(int)
    for i in cards:
        cards_dict[i] += 1
    new_dict = {}
    for k, v in cards_dict.items():
        new_dict[EnvCard2RealCard[k]] = v
    return new_dict

player_index = ["landlord","landlord_down","landlord_up"]

def action_seq2dict(action_seq, deep_pred):
    dict = {}
    for index,action in enumerate(action_seq):
        action_dict = list2dict(action)
        rounded_value = np.round(deep_pred[index], 2)
        dict["action_{}".format(index)] = {"cards":action_dict,"recommend value":"{:.2f}".format(rounded_value.item())+'%'}
    return dict

def get_sorted_indices(array):
    # 使用排序后数组的元素作为键，原始索引作为值，然后按降序排列
    sorted_indices = sorted(range(len(array)), key=lambda i: -array[i])
    return sorted_indices

def legal_actions_prompt(legal_actions, deep_pred):
    sorted_index = get_sorted_indices(deep_pred)
    action_seq_dict = action_seq2dict(legal_actions,deep_pred)
    json_str = json.dumps(action_seq_dict)
    prompt = """---------- legal actions ----------\nBased on the actions of the two players who played before you, the current legal actions are as \
follows: {}""".format(json_str)
    if len(legal_actions)>3:
        recommend_num = 3
    else: recommend_num = len(legal_actions)
    prompt+="""\n---------- recommend actions ----------\n"""
    prompt+="""The most {} recommend actions is/are:""".format(recommend_num)
    for i in range(recommend_num):
        prompt+=""" action_{}""".format(sorted_index[i])

    prompt+="""\nThe recommend value of each action is provided by another RL model, you can use it as a reference. \
Check if the recommend action is reasonable, and then make your final decision.\
YOU HAVE TO CHOOSE ONE OF THEM AS YOUR FINAL DECISION!\n"""
    if [] not in legal_actions:
        prompt += "YOU HAVE TO CHOOSE SOMETHING, AND YOU CAN'T PASS THIS TURN!!!"
    return prompt

if __name__ == '__main__':
    print(get_sorted_indices([3,4,1,2,5]))

    print(legal_actions_prompt([[3,4,5,6,7],[5,6,7,8,9]],[3,5]))