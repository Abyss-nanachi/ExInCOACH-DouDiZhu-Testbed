def ending_prompt():
    return """---------- OUTPUT FORMAT: ---------- 
Please analyse the game progress, observe the previous players' actions, analyse their intentions, analyse your own cards, \
check if the recommended action is reasonable. 
Note that the recommended action is very reliable, if you can't find obvious mistake, you should choose the first recommended action.
If the first recommended action is obviously unreasonable, you should analyse the second recommended action and so on.
Give your thought and choice in following format, DO NOT RESPOND ANYTHING OUTSIDE OF THIS JSON, DO NOT ADD ANY DETAILED REASONING OR EXPLANATION AFTER THE JSON:
{
"draft":"this part will not be shown to the user, you could put your thought here freely.",
"game_progress":"analyse the game progress, is the game in the early stage or the late stage, is the landlord or the farmer winning, what should your strategy be",
"landlord_intention":"analyse the landlord's historical actions, analyse the landlord's intention",
"landlord_down_intention":"analyse the landlord_down's historical actions, analyse the landlord_down's intention",
"landlord_up_intention":"analyse the landlord_up's historical actions, analyse the landlord_up's intention",
"own_cards":"analyse your own cards",
"RL_recommended_action":"analyse the first recommended action, is it reasonable, if it is, you should follow it, if not, point out the mistake. If the first action is not reasonable, analyse the second action and so on.",
"Reasoning":"Based on the analyses before, make the final decision in the recommended action(s). DO NOT MAKE ANY DECISION BEFORE YOUR ANALYSES ARE DONE",
"Action":integer,choose from legal actions, if you want to choose action_1, then "Action":1
}"""