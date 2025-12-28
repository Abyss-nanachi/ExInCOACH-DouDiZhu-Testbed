import collections
import json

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

def player_hand_cards_prompt(player_hand_cards):
    cards_dict = list2dict(player_hand_cards)
    json_str = json.dumps(cards_dict)
    prompt = """----------hand cards----------
Your hand cards are: {}""".format(json_str)
    return prompt


if __name__ == '__main__':
    player_hand_cards = [3,3,4,4,5,5,6,6,6,6, 20, 30]
    print(player_hand_cards_prompt(player_hand_cards))