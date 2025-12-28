import logging
import time

from douzero.evaluation.llm_agent.prompt_factory.prompt_maker import make_prompt
# from douzero.evaluation.llm_agent.prompt_factory.rule_prompt import rule_prompt
# from douzero.evaluation.llm_agent.prompt_factory.player_position_prompt import player_position_prompt
# from douzero.evaluation.llm_agent.prompt_factory.player_hand_cards_prompt import player_hand_cards_prompt
# from douzero.evaluation.llm_agent.prompt_factory.num_cards_left_dict_prompt import num_cards_left_dict_prompt
# from douzero.evaluation.llm_agent.prompt_factory.three_landlord_cards_prompt import three_landlord_cards_prompt
# from douzero.evaluation.llm_agent.prompt_factory.card_play_action_seq_prompt import card_play_action_seq_prompt
# from douzero.evaluation.llm_agent.prompt_factory.other_hand_cards_prompt import other_hand_cards_prompt
# from douzero.evaluation.llm_agent.prompt_factory.legal_actions_prompt import legal_actions_prompt
# from douzero.evaluation.llm_agent.prompt_factory.last_move_prompt import last_move_prompt
# from douzero.evaluation.llm_agent.prompt_factory.last_two_moves_prompt import last_two_moves_prompt
# from douzero.evaluation.llm_agent.prompt_factory.last_move_dict_prompt import last_move_dict_prompt
# from douzero.evaluation.llm_agent.prompt_factory.ending_prompt import ending_prompt
# from douzero.evaluation.llm_agent.response_factory.zhipu_glms import obs2action

import torch
import numpy as np

from douzero.env.env import get_obs


model_path_dict={
    "landlord":"baselines/douzero_WP/landlord.ckpt",
    "landlord_up":"baselines/douzero_WP/landlord_up.ckpt",
    "landlord_down":"baselines/douzero_WP/landlord_down.ckpt"
}


def softmax(x):
    x = x - np.max(x)  # 减去最大值，提高数值稳定性
    exp_x = np.exp(x)
    return exp_x / np.sum(exp_x, axis=0)

def _load_model(position, model_path):
    from douzero.dmc.models import model_dict
    model = model_dict[position]()
    model_state_dict = model.state_dict()
    if torch.cuda.is_available():
        pretrained = torch.load(model_path, map_location='cuda:0')
    else:
        pretrained = torch.load(model_path, map_location='cpu')
    pretrained = {k: v for k, v in pretrained.items() if k in model_state_dict}
    model_state_dict.update(pretrained)
    model.load_state_dict(model_state_dict)
    if torch.cuda.is_available():
        model.cuda()
    model.eval()
    return model
default_obs = ["rule","player_position","player_hand_cards","num_cards_left_dict","other_hand_cards","three_landlord_cards","card_play_action_seq","legal_actions","last_move","last_two_moves","last_move_dict","ending"]

class LLMAgent(object):

    def __init__(self, position):
        self.name = 'LLM'
        self.position = position
        self.model_path = model_path_dict[position]
        self.model = _load_model(position, self.model_path)

    def act(self, infoset):
        if len(infoset.legal_actions) == 1:
            return infoset.legal_actions[0]
        obs = get_obs(infoset)

        z_batch = torch.from_numpy(obs['z_batch']).float()
        x_batch = torch.from_numpy(obs['x_batch']).float()
        if torch.cuda.is_available():
            z_batch, x_batch = z_batch.cuda(), x_batch.cuda()
        y_pred = self.model.forward(z_batch, x_batch, return_value=True)['values']
        y_pred = y_pred.detach().cpu().numpy()
        # print(y_pred)
        y_pred_percent = softmax(y_pred) * 100
        # print(y_pred_percent)
        best_action_index = np.argmax(y_pred, axis=0)[0]
        best_action = infoset.legal_actions[best_action_index]
        # try:
        #     _, history, action = make_prompt(infoset, default_obs,"",[],y_pred_percent,best_action_index)
        #     if 0 <= action <= len(infoset.legal_actions):
        #         return infoset.legal_actions[action]
        #     for i in range(5): # 重试
        #         try:
        #             _, history, action = make_prompt(infoset, [],"Action not in legal_actions, try again",history,y_pred_percent,best_action_index)
        #             if 0 <= action <= len(infoset.legal_actions):
        #                 return infoset.legal_actions[action]
        #             else:
        #                 print("Action not in legal_actions")
        #                 print("history:", history[-2], history[-1])
        #         except Exception as e:
        #             print(e,"retry")
        #             with open('llm_agent_log.txt', 'a') as file:  # 同样使用追加模式
        #                 file.write(f"An error occurred: {e}\n\n")
        #             time.sleep(1)
        # except Exception as e:
        #     with open('llm_agent_log.txt', 'a') as file:  # 同样使用追加模式
        #         file.write(f"An error occurred: {e}\n\n")
        #     print("Retried 5 times, failed")
        #     return best_action
        # 尝试获取合法动作，最多重试5次
        max_retries = 5
        for attempt in range(max_retries):
            try:
                _, history, action = make_prompt(infoset, default_obs, "", [], y_pred_percent, best_action_index)
                if 0 <= action < len(infoset.legal_actions):  # 注意这里的范围检查
                    return infoset.legal_actions[action]
                else:
                    print("Action not in legal_actions")
                    print("history:", history[-2], history[-1])
            except Exception as e:
                print(f"Attempt {attempt + 1}/{max_retries} failed: {e}")
                with open('llm_agent_log.txt', 'a') as file:
                    file.write(f"Attempt {attempt + 1}/{max_retries} failed: {e}\n")
                time.sleep(1)  # 等待一段时间后重试
        # 如果重试5次后仍然失败，返回最佳动作
        print("Retried 5 times, failed")
        return best_action


# class LLMAgent(object):
#
#     def __init__(self, position):
#         self.name = 'LLM'
#         self.position = position
#
#     def act(self, infoset):
#         if len(infoset.legal_actions) == 1:
#             return infoset.legal_actions[0]
#         try:
#             prompt = ""
#             prompt += rule_prompt()
#             prompt += '\n'
#             with open('llm_agent_log.txt', 'a') as file:
#                 file.write("Added rule_prompt\n")
#
#             prompt += player_position_prompt(infoset.player_position)
#             prompt += '\n'
#             with open('llm_agent_log.txt', 'a') as file:
#                 file.write("Added player_position_prompt\n")
#
#             prompt += player_hand_cards_prompt(infoset.player_hand_cards)
#             prompt += '\n'
#             with open('llm_agent_log.txt', 'a') as file:
#                 file.write("Added player_hand_cards_prompt\n")
#
#             prompt += num_cards_left_dict_prompt(infoset.num_cards_left_dict)
#             prompt += '\n'
#             with open('llm_agent_log.txt', 'a') as file:
#                 file.write("Added num_cards_left_dict_prompt\n")
#
#             prompt += three_landlord_cards_prompt(infoset.three_landlord_cards)
#             prompt += '\n'
#             with open('llm_agent_log.txt', 'a') as file:
#                 file.write("Added three_landlord_cards_prompt\n")
#
#             prompt += card_play_action_seq_prompt(infoset.card_play_action_seq)
#             prompt += '\n'
#             with open('llm_agent_log.txt', 'a') as file:
#                 file.write("Added card_play_action_seq_prompt\n")
#
#             prompt += last_move_prompt(infoset.last_move)
#             prompt += '\n'
#             with open('llm_agent_log.txt', 'a') as file:
#                 file.write("Added last_move_prompt\n")
#
#             prompt += last_two_moves_prompt(infoset.last_two_moves)
#             prompt += '\n'
#             with open('llm_agent_log.txt', 'a') as file:
#                 file.write("Added last_two_moves_prompt\n")
#
#             prompt += last_move_dict_prompt(infoset.last_move_dict)
#             prompt += '\n'
#             with open('llm_agent_log.txt', 'a') as file:
#                 file.write("Added last_move_dict_prompt\n")
#
#             prompt += other_hand_cards_prompt(infoset.other_hand_cards)
#             prompt += '\n'
#             with open('llm_agent_log.txt', 'a') as file:
#                 file.write("Added other_hand_cards_prompt\n")
#
#             prompt += legal_actions_prompt(infoset.legal_actions)
#             prompt += '\n'
#             with open('llm_agent_log.txt', 'a') as file:
#                 file.write("Added legal_actions_prompt\n")
#
#             prompt += ending_prompt()
#             with open('llm_agent_log.txt', 'a') as file:
#                 file.write("Added ending_prompt\n")
#
#             action = obs2action(prompt)
#             with open('llm_agent_log.txt', 'a') as file:
#                 file.write("Action generated\n")
#
#             # 将prompt, action和action是否在infoset.legal_actions中的结果写入文件
#             with open('llm_agent_log.txt', 'a',encoding='utf-8') as file:  # 'a'表示追加模式
#                 file.write("Prompt:\n")
#                 file.write(prompt)
#                 file.write("\nAction:\n")
#                 file.write(str(action))
#                 file.write("\nlegal_Action:\n")
#                 file.write(str(infoset.legal_actions))
#                 file.write("\nAction in legal_actions:\n")
#                 file.write(str(action in infoset.legal_actions))
#                 file.write("\n\n")  # 添加空行以分隔不同的记录
#             if action in infoset.legal_actions:
#                 return action
#             else:
#                 max_retry = 3
#                 for i in range(max_retry):
#                     action = obs2action(prompt)
#                     if action in infoset.legal_actions:
#                         return action
#                 logging.error("Failed to generate a legal action after %d retries", max_retry)
#                 return []
#         except Exception as e:
#             with open('llm_agent_log.txt', 'a') as file:  # 同样使用追加模式
#                 file.write(f"An error occurred: {e}\n\n")
#             return []