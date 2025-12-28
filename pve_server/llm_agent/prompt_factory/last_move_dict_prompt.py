import collections
import json

EnvCard2RealCard = {3: '3', 4: '4', 5: '5', 6: '6', 7: '7',
                    8: '8', 9: '9', 10: '10', 11: 'J', 12: 'Q',
                    13: 'K', 14: 'A', 17: '2', 20: 'X', 30: 'D'}

def list2dict(cards):
    cards_dict = collections.defaultdict(int)
    for i in cards:
        cards_dict[i] += 1
    new_dict = {}
    for k, v in cards_dict.items():
        new_dict[EnvCard2RealCard[k]] = v
    return new_dict

def last_move_dict_prompt(last_move_dict):
    print(last_move_dict)
    prompt = "---------- last moves of each player ----------\nThe last actions of the current three players are respectively:\n"
    last_move_dict2 = {}
    for key,value in enumerate(last_move_dict):
        last_move_dict2[key] = list2dict(value)
        if len(value)==0:
            last_move_dict2[key] = "pass"
    json_str = json.dumps(last_move_dict2)
    prompt += json_str
    return prompt


if __name__ == '__main__':
    player_hand_cards = {"landlord":[3,3,4,4,5,5,6,6,6,6, 20, 30],"landlord_down":[],"landlord_up":[20,30]}
    print(last_move_dict_prompt(player_hand_cards))