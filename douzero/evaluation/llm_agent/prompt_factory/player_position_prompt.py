def player_position_prompt(player_position):
    prompt = f"""----------player position----------
Your position is {player_position}."""
    if player_position=="landlord":
        prompt += """
The main task of the landlord is to try to prevent the other two players (the peasants) from \
playing out their hands first. The landlord has certain advantages in the game, such as being able to draw \
a few more cards and having the initial play. However, at the same time, the landlord also faces greater \
challenges because he is the common target of the other two peasants."""
    elif player_position=="landlord_down":
        prompt += """
The main task of the player downstream from the landlord is to cooperate with the other peasant\
 (the other opponent of the landlord), jointly fight against the landlord, try to prevent the landlord from\
 playing out his hand first, and strive for either himself or the other peasant to play out their cards first\
 to win."""
    elif player_position=="landlord_up":
        prompt += """
The main task of the player upstream from the landlord is to closely cooperate with the downstream\
 player (the other peasant), jointly fight against the landlord, try to prevent the landlord from playing out\
 his hand first, and strive for either himself or the downstream player to play out their cards first to\
 win."""
    else: return "error"
    return prompt

if __name__ == '__main__':
    print(player_position_prompt("landlord_down"))