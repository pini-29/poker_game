

from prints import print_final_computer,print_final_player,print_hand
from manage_cards import create_deak,get_card,get_five_cards
from game import get_changes,change_cards,chek_computer_hand,rank_card,is_win,chek_computer_hand
def run():
    rounds = 0
    player_points = 0
    computer_points = 0
    while rounds < 10:
       rounds += 1
       cards = create_deak()

       player_hand = []
       get_five_cards(cards,player_hand)
      
       computer_hand = []
       get_five_cards(cards,computer_hand)
       print(computer_hand)
       chek_computer_hand(cards,computer_hand)
       
       
       show_hand = print_hand(player_hand)
       print(show_hand)
       
       index = get_changes()
       if index:
            change_cards(cards,player_hand,index)
       
       player_finel = print_final_player(player_hand)
       print(player_finel)
       computer_finel = print_final_computer(computer_hand)
       print(computer_finel)
       

       player = rank_card(player_hand)
       computer = rank_card(computer_hand)
       winner = is_win(player,computer)
       if winner == "player":
           print("You win the hand! ")
           player_points +=1
       elif winner == "computer":
           print("Computer win the hand! ")
           
           computer_points += 1
       print()

       if player_points == 6 or computer_points == 6:
            print ("Game over")
            if player_points == 6:
                print("You win the game! ")
            else:
                print("Computer win the game! ")
    print("Game over! ")
    if player_points > computer_points:
        print ("You win the game! ")
    else:
        print ("Computer win the game! ")
    
run()





        