from douzero.evaluation.llm_agent.prompt_factory.rule_prompt import rule_prompt
from douzero.evaluation.llm_agent.prompt_factory.player_position_prompt import player_position_prompt
from douzero.evaluation.llm_agent.prompt_factory.player_hand_cards_prompt import player_hand_cards_prompt
from douzero.evaluation.llm_agent.prompt_factory.num_cards_left_dict_prompt import num_cards_left_dict_prompt
from douzero.evaluation.llm_agent.prompt_factory.three_landlord_cards_prompt import three_landlord_cards_prompt
from douzero.evaluation.llm_agent.prompt_factory.card_play_action_seq_prompt import card_play_action_seq_prompt
from douzero.evaluation.llm_agent.prompt_factory.other_hand_cards_prompt import other_hand_cards_prompt
from douzero.evaluation.llm_agent.prompt_factory.legal_actions_prompt import legal_actions_prompt
from douzero.evaluation.llm_agent.prompt_factory.last_move_prompt import last_move_prompt
from douzero.evaluation.llm_agent.prompt_factory.last_two_moves_prompt import last_two_moves_prompt
from douzero.evaluation.llm_agent.prompt_factory.last_move_dict_prompt import last_move_dict_prompt
from douzero.evaluation.llm_agent.prompt_factory.ending_prompt import ending_prompt


default_obs = ["rule","player_position","player_hand_cards","num_cards_left_dict","three_landlord_cards","card_play_action_seq","other_hand_cards","legal_actions","last_move","last_two_moves","last_move_dict"]


def make_prompt(infoset, obs:[str],error_message:str, history:list, deep_pred, deep_pred_index):
    if history:
        messages = history
        messages.append({"role": "user", "content": error_message})
    if obs:
        messages = []
        prompt = ""
        for item in obs:
            if item == "rule":
                messages.append( {"role": "system", "content": rule_prompt()})
                messages.append( {"role": "assistant",
                                  "content":"OK, I understand the rules of Fight the Landlord and I will follow them in my decision-making process."})
                messages.append( {"role": "system",
                                  "content": """Now you are a senior Fight the Landlord player who is very familiar with the rules of Fight the Landlord and is very good at making decisions that comply with the rules of the game based on your observations of the card game and the assist of the RL model (which is a really expert in the Fight the Landlord game). \
The user will give you a series of observations about the current state of the game, and you need to respond to these observations with specific JSON format."""})
                messages.append({"role": "assistant",
                                 "content": "Sure, I will fully respect and trust the recommendations given by the RL model. I'm ready to start."})
            elif item == "player_position":
                prompt += player_position_prompt(infoset.player_position)
                prompt += '\n'
            elif item == "player_hand_cards":
                prompt += player_hand_cards_prompt(infoset.player_hand_cards)
                prompt += '\n'
            elif item == "num_cards_left_dict":
                prompt += num_cards_left_dict_prompt(infoset.num_cards_left_dict)
                prompt += '\n'
            elif item == "three_landlord_cards":
                prompt += three_landlord_cards_prompt(infoset.three_landlord_cards)
                prompt += '\n'
            elif item == "card_play_action_seq":
                prompt += card_play_action_seq_prompt(infoset.card_play_action_seq)
                prompt += '\n'
            elif item == "other_hand_cards":
                prompt += other_hand_cards_prompt(infoset.other_hand_cards)
                prompt += '\n'
            elif item == "legal_actions":
                prompt += legal_actions_prompt(infoset.legal_actions, deep_pred)
                prompt += '\n'
            elif item == "last_move":
                prompt += last_move_prompt(infoset.last_move)
                prompt += '\n'
            elif item == "last_two_moves":
                prompt += last_two_moves_prompt(infoset.last_two_moves)
                prompt += '\n'
            elif item == "last_move_dict":
                prompt += last_move_dict_prompt(infoset.last_move_dict)
                prompt += '\n'
            elif item == "ending":
                prompt += ending_prompt()
        #print(prompt)
        RED = '\033[31m'
        RESET = '\033[0m'  # 重置所有属性
        #print(f"{RED}----------------------------------------------{RESET}")
        messages.append({"role": "user", "content": prompt})
    if infoset.player_position == "landlord":
        from douzero.evaluation.llm_agent.response_factory.qwen2_5_max import llm_respond, obs2action
    else:
        from douzero.evaluation.llm_agent.response_factory.openai import llm_respond, obs2action

    text,data = llm_respond(messages, deep_pred_index)
    action = data.Action
    history = messages
    history.append({"role": "assistant", "content": text})
    return text, history, action