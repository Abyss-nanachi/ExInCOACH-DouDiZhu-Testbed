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

def last_move_prompt(last_move):
    if len(last_move) == 0:
        return "---------- last move ----------\nThe previous two players did not play any cards, so it’s your turn to play. You can freely choose the \
card combination you want to play. You are NOT ALLOWED TO PASS in this turn! YOU MUST CHOOSE A LEGAL CARD COMBINATION \
from legal actions!"
    else:
        cards_dict = list2dict(last_move)
        json_str = json.dumps(cards_dict)
        prompt = """The last legal action was as follows:{}
you can choose to play a larger card combination of the same type, or skip your turn to play.""".format(json_str)
        return prompt


if __name__ == '__main__':
    player_hand_cards = []
    print(last_move_prompt(player_hand_cards))