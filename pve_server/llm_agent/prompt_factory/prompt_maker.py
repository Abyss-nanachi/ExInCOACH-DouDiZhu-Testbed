from .card_play_action_seq_prompt import card_play_action_seq_prompt
from .ending_prompt import ending_prompt
from .last_move_dict_prompt  import last_move_dict_prompt
from .last_move_prompt import last_move_prompt
from .last_two_moves_prompt import last_two_moves_prompt
from .legal_actions_prompt import legal_actions_prompt
from .num_cards_left_dict_prompt import num_cards_left_dict_prompt
from .other_hand_cards_prompt import other_hand_cards_prompt
from .player_hand_cards_prompt import player_hand_cards_prompt
from .player_position_prompt import player_position_prompt
from .rule_prompt import rule_prompt
from .three_landlord_cards_prompt import three_landlord_cards_prompt
from ..response_factory.deepseek_v3 import llm_respond
# from ..response_factory.deepseek_v3 import llm_respond_row
# from ..response_factory.qwen import llm_respond
# from ..response_factory.qwen import llm_respond_row
from  ..response_factory.openai import llm_respond_row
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
                prompt += num_cards_left_dict_prompt(infoset.num_cards_left)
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
                prompt += last_move_prompt(infoset.rival_move)
                prompt += '\n'

            elif item == "last_two_moves":
                prompt += last_two_moves_prompt(infoset.last_moves)
                prompt += '\n'

            elif item == "last_move_dict":
                prompt += last_move_dict_prompt(infoset.played_cards)
                prompt += '\n'
            elif item == "ending":
                prompt += ending_prompt()
        # print(prompt)
        RED = '\033[31m'
        RESET = '\033[0m'  # 重置所有属性
        #print(f"{RED}----------------------------------------------{RESET}")
        messages.append({"role": "user", "content": prompt})
    text,data = llm_respond(messages, deep_pred_index)
    print(data)
    action = data.Action
    history = messages
    history.append({"role": "assistant", "content": text})
    return text, history, action


def make_tutor_prompt(history: list, query: str):
    messages = history
    if query=='noNeed':
        messages.append({"role": "system", "content": """From now on, you will act as a game counselor. You need to provide a reasonable explanation based on the Action you ultimately chose in the historical dialogue.
        If a player asks you, “Analyze the current situation and give advice.” you should reply with the following content:
        1. The current state of the game.
        2. The intentions of the other players.
        3. The optimal choice at the moment (must be consistent with the conclusion in the chat history).
        4. The rules applicable to the optimal choice (find the relevant text in the Basic Rules).
        5. The reason for the decision (you need to hide the fact that your decision relies on an RL model from the player. Instead, you should come up with a reasonable decision-making rationale).
        6. If the player asks more specific questions, please respond based on the information you already know.
        7. In your answers, you need to hide the fact that your decision relies on an RL model from the player. Instead, you should come up with a reasonable decision-making rationale.
         **Your responses should always be in HTML format**. Ensure that your explanations use HTML tags for formatting, such as <p>, <strong>, <em>, <ul>, <li>, etc. For example, when providing the advice, you can use <p> for paragraphs, <strong> for important points, and <ul> for lists.
         """})
        messages.append({"role": "user", "content": """Analyze the current situation and give advice."""})
    else:

        messages.append({"role": "user", "content": query})
        messages.append({"role": "user", "content": """**Your responses should always be in HTML format**. Ensure that your explanations use HTML tags for formatting, such as <p>, <strong>, <em>, <ul>, <li>, etc. For example, when providing the advice, you can use <p> for paragraphs, <strong> for important points, and <ul> for lists."""})
    text = llm_respond_row(messages)
    history = messages
    history.append({"role": "assistant", "content": text})
    return text, history