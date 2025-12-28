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

def last_two_moves_prompt(last_two_moves):
    if last_two_moves[0] == [] and last_two_moves[1] == []:
        return "---------- last two moves ----------\nBoth players pass"
    prompt = "---------- last two moves ----------\nThe action of the previous player was as follows:\n"
    if last_two_moves[0] == []:
        prompt += "Pass"
    else:
        prompt += json.dumps(list2dict(last_two_moves[0]))
    prompt += "\n"
    prompt += "The action of the player before the previous player was as follows:\n"
    if last_two_moves[1] == []:
        prompt += "Pass"
    else:
        prompt += json.dumps(list2dict(last_two_moves[1]))
    # prompt += "\n"
    return prompt


if __name__ == '__main__':
    player_hand_cards = [[3,3,4,4,5,5],[6,6,7,7,8,8]]
    print(last_two_moves_prompt(player_hand_cards))