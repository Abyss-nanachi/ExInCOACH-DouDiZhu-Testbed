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

player_index = ["landlord","landlord_down","landlord_up"]

def action_seq2dict(action_seq):
    dict = {}
    for index,action in enumerate(action_seq):
        action_dict = {"player": player_index[index % 3],"cards":list2dict(action)}
        dict["turn_{}".format(index)] = action_dict
    return dict

def card_play_action_seq_prompt(card_play_action_seq):
    action_seq_dict = action_seq2dict(card_play_action_seq)
    json_str = json.dumps(action_seq_dict)
    prompt = """---------- game history ----------\nThe history of card play and action sequence is as follows: {}""".format(json_str)
    return prompt


if __name__ == '__main__':
    player_hand_cards = [[3,3,3,3],[4,4,4,4],[6,6,6,6],[20,30]]
    print(card_play_action_seq_prompt(player_hand_cards))