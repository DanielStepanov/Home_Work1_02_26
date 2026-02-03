
import random
player_score: int = 0
computer_score: int = 0
while True:
    if player_score >= 10 or (computer_score >= 10):
        break
    else:
        print("The score is Player:", player_score,",and the Computer is:", computer_score)
        p_suit = random.choice(["❤️", "♦️", "♣️", "♠️"])
        p_card = random.choice([2, 3, 4, 5, 6, 7, 8, 9, 10, 'J', 'Q', 'K', 'A'])
        print("Players card is:", p_card, p_suit)
        c_suit = random.choice(["❤️", "♦️", "♣️", "♠️"])
        c_card = random.choice([2, 3, 4, 5, 6, 7, 8, 9, 10, 'J', 'Q', 'K', 'A'])
        print("Computer card is:", c_card, c_suit)
        #convert player's card
        if p_card == 'J':
            p_card = 11
        elif p_card == 'Q':
            p_card = 12
        elif p_card == 'K':
            p_card = 13
        elif p_card == 'A':
            p_card = 14
        else:
            p_card = int(p_card)
        #convert computer's card
        if c_card == 'J':
            c_card = 11
        elif c_card == 'Q':
            c_card = 12
        elif c_card == 'K':
            c_card = 13
        elif c_card == 'A':
            c_card = 14
        else:
            c_card = int(c_card)

        if p_card > c_card:
            player_score += 1
            print("Player wins this round!")
        elif c_card > p_card:
            computer_score += 1
            print("Computer wins this round!")
        else:
            print("Draw")
if player_score > computer_score:
    print("Player wins!")
else:
    print("Computer wins!")
