import random
def create_deak():
    cards = []
    rank = ["H","D","C","S"]
    for i in range(2,15):
        for r in rank:
            cards.append((i,r))
    random.shuffle(cards)
    return cards
def get_card(deak):
    card = random.choice(deak)
    return card
def get_five_cards(deak,hand):
    for i in range(5):
        hand.append(get_card(deak))
    return hand