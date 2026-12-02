def print_hand(hand):
    values = [f"{rank}{card}" for card,rank in hand]

    return f"Your hand: [1] {values[0]}  [2] {values[1]} [3] {values[2]} [4] {values[3]} [5] {values[4]}"
def print_final_player(p_hand):
    
    p_values = [f"{rank}{card}" for card,rank in p_hand]
    
    return f"Your final hand: {p_values[0]} {p_values[1]} {p_values[2]} {p_values[3]} {p_values[4]}"

def print_final_computer(c_hand):
    c_values = [f"{rank}{card}" for card,rank in c_hand]
    return f"Computer hand: {c_values[0]} {c_values[1]} {c_values[2]} {c_values[3]} {c_values[4]} "