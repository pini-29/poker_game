from manage_cards import get_card
def get_changes():
       while True:
          try:
             
             choice = input("Replace up to 3 cards (Enter to keep all) > ")
             if choice == "":
                return
             listi = choice.split(' ')
             index = [int(index) for index in listi]
             if 0 in index:
                print("enter betwen 1-5")
                continue
             if len(index) > 3:
                continue
             return index
          except ValueError:
             print("Please enter number")
def change_cards(deak,hand: list,index):
    for i in index:
        hand.pop(i-1)
        hand.insert(i-1,get_card(deak))

def chek_computer_hand(deak,hand):
    listi = []
    nums = list(map(lambda n: n[0],hand))
    value = 0
    for i,j in hand:
        listi.append(j)
    if len(set(listi)) == 1:
        return
    
    for num in nums:
        if nums.count(num) >= 2:
            value = num
    
    index = 0
    indexs = []
    for t in hand:
        index += 1
        if len(indexs) == 3:
            break
        if t[0] != value:
            indexs.append(index)
    change_cards(deak,hand,indexs)



        

    
    
    
    
    
def rank_card(hand):
    listi = []
    nums = list(map(lambda n: n[0],hand))
    print(nums)
    for i,j in hand:
        listi.append(j)
    if len(set(listi)) == 1:
        rank = (5,hand[0][1])
        print(rank)
        return rank
    
    for num in nums:
        if nums.count(num) >= 4:
            rank = (7,num)
            print(rank)
            return rank 
        elif nums.count(num) == 3:
            if len(set(nums)) == 2:
                rank = (6,(num))
                print(rank)

                return rank
            else:
                rank = (4,num)
                print(rank)
                return rank
        elif nums.count(num) == 2:
            if len(set(nums)) == 3:
                rank = (3,num)
                print(rank)
                return rank
            else:
                rank = (2,num)
                print(rank)
                return rank
    bigest = sorted(nums)
    rank = (1,max(bigest)) 
    print(rank)
    return rank

def is_win(player_rank,computer_rank):
    if player_rank[0] > computer_rank[0]:
        
        return "player"
    elif player_rank[0] < computer_rank[0]:

        return "computer"
    elif player_rank[0] == computer_rank[0]:

        if player_rank[1] > computer_rank[1]:
        
            return "player"
        elif player_rank[1] < computer_rank[1]:
            return "computer"
        else:
            return "tie"





