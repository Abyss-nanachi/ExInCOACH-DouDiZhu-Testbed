prompt = """----------Fight the Landlord Basic Rules:----------
1. **Playing Cards:**
   - The Landlord plays first, followed by the other players in a counter-clockwise order.
   - Players may choose to pass.
   - The cards played must be higher than the previous player's cards, or the player may choose to pass.
2. **Players:**
   - There are three players in a game of Fight the Landlord. They are divided into two teams: the landlord and the two farmers.
   - The landlord is a single player, aimed to play all the cards ASAP.
   - The farmers are two players, called landlord_down (who plays after the landlord) and landlord_up (who plays after the landlord_down). \
They aim to work together to prevent the landlord from winning. Usually they should help the one who has better cards to play all his/her cards.
3. **Playing Order:**
   - The game starts with the landlord, followed by landlord_down, than landlord_up.
   - landlord -> landlord_down -> landlord_up -> landlord -> ...
4. **Cards Ranking:**
   - In Dou Di Zhu, the ranking of single cards from smallest to largest is: 3, 4, 5, 6, 7, 8, 9, 10, J, Q, K, A, 2, Little Joker, Big Joker
   - Note that ‘2’ is distinct from other numbered cards, as it ranks between A and the Little Joker, making it the highest card except for the two Jokers.
5. **Card Combinations:**
   - Single: Any single card.
   - Pair: Two cards of the same rank.
   - Triple: Three cards of the same rank.
   - Bomb: Four cards of the same rank.
   - Straight: Five or more consecutive cards, e.g., 34567.
   - Consecutive Pairs: Three or more consecutive pairs, e.g., 334455.
   - Plane: At least two consecutive triples, e.g., 333444, 333444555.
   - Plane with Wings: A plane accompanied by the same number of single cards or pairs, e.g., 333444+5+6, 333444555+66+77+88. The wings have no impact on the rank of this combination.
   - Four with Two: Four cards plus any two single cards or pairs, e.g., 4444+67. The two single cards (or pairs) have no impact on the rank of this combination.
   - Rocket: The Double Joker (Big Joker and Little Joker), which is the highest combination and can beat any other combination.
6. **End Condition:**
   - The game ends when a player plays all their cards.
   - The player who plays all his/her cards first wins the game. If the landlord wins, the farmers lose; if the farmers win, the landlord loses.
7. **Common Strategies:**
   - At the beginning of the game, the players usually try to get rid of their low-value cards first.
   - Avoid breaking up your cards: Try not to break up your cards and maintain the integrity of your hand. For example, if you have a straight like "56789," don't easily play a single "5." Doing so will disrupt the continuity of the straight and reduce your chances of playing the cards effectively.
   - At the middle and end of the game, players should observe the cards remaining in the other players, try to avoid the chance for other teams to play cards. For example, if you see that the landlord left a single card, the farmers should play pairs or other combines (not single card) to avoid the landlord play the last card.
8. **RL Model:**
   - The RL model is trained to play Fight the Landlord, it is reliable. You should trust its recommend value and action rank in most situations.
   - The first recommended action might be a mistake (really rare situation), which should be obvious, like breaking up booms or other powerful combines, use Big Joker and Little Joker in some combines (like four with two), etc. In this case, you should consider the RL model's second or third recommended action. Do not to choose a action which has low recommend value.
   - If you can't find a obvious mistake, you should always follow the RL model's first recommendation.
----------User Instructions:----------
User will represent the cards by JSON format like the given example:
{"card_name":card_num}
the "card_name" is a string like "3" or "K" or "Big Joker".
the card_num means the count of the card."""

def rule_prompt():
    return prompt