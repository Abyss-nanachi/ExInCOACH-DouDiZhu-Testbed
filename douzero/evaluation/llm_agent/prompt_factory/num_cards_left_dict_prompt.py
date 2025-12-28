import json


def num_cards_left_dict_prompt(num_cards_left_dict):
    json_str = json.dumps(num_cards_left_dict)
    prompt = """----------cards left----------
The number of cards left for each player (including yourself) is as follows: {}""".format(json_str)
    return prompt

if __name__ == '__main__':
    num_cards_left_dict = {'landlord':10,
                           'landlord_down':5,
                            'landlord_up':5}
    print(num_cards_left_dict_prompt(num_cards_left_dict))