#!/usr/bin/python
import random
player=""
computer=""
sym1="X"
sym2="O"
computer_choices=[0,1,2,3,4,5,6,7,8]
player_choices=[0,1,2,3,4,5,6,7,8]
all_choices={}
def toss(user_data:int)-> str:
    global player,computer
    if  (user_data==0 or user_data==1):
        selection=random.randint(0,1)
        if selection==user_data:
            print("Player wins the toss")
            player=sym1
            computer=sym2
        else:
            print("Computer wins the toss")
            player=sym2
            computer=sym1
    else:
        print("Please enter 0 or 1")

def computer_turn(symbol:str):
    print("\n")
    computer_choice=random.choice(computer_choices)
    #computer_choice=3
    all_choices[computer_choice]=symbol
    computer_choices.remove(computer_choice)
    player_choices.remove(computer_choice)
    for i in range(9):
        if i in all_choices:
            if i==3 or i==6:
                print("\n",end="")
            print(f"|{all_choices[i]} |",end="")
            continue
        if i==3 or i==6:
            print("\n",end="|__|")
        else:
            print("|__|",end="")

def player_turn(symbol:str):
    print("\n")
    player_choice=int(input("Enter the box position: "))
    player_choice-=1
    if player_choice in player_choices:
        all_choices[player_choice]=symbol
        computer_choices.remove(player_choice)
        player_choices.remove(player_choice)  
        for i in range(9):
            if i in all_choices:
                if i==3 or i==6:
                    print("\n",end="")
                print(f"|{all_choices[i]} |",end="")
                continue
            if i==3 or i==6:
                print("\n",end="|__|")
            else:
                print("|__|",end="")
    else:
        print("Already filled. Please Choose another")
        player_turn(symbol)

def check_win(symbol):
    # Check all win conditions
    win_conditions = [
        [0, 1, 2], [3, 4, 5], [6, 7, 8],  # Rows
        [0, 3, 6], [1, 4, 7], [2, 5, 8],  # Columns
        [0, 4, 8], [2, 4, 6]              # Diagonals
    ]
    
    for condition in win_conditions:
        if all(pos in all_choices and all_choices[pos] == symbol for pos in condition):
            return True
    return False

def check_draw():
    return len(all_choices) == 9


try:
    _user_=int(input("Press 0 for 'Heads' or '1' for Tails: "))
    toss(_user_)
    print(f"Player: {player}")
    print(f"Computer: {computer}")
except:
    print("Only 0 & 1 are acceptable")

game_over=False
while not game_over:
 
    if computer==sym1:
        computer_turn(symbol=sym1)
        
        if check_win(sym1):
            game_over=True
            print("\nComputer Wins")
        elif check_draw():
            game_over = True
            print("\nIt's a Draw!")
        else:
            player_turn(symbol=sym2)
            if check_win(sym2):
                game_over=True
                print("\nPlayer Wins")
            elif check_draw():
                game_over = True
                print("\nIt's a Draw!")
    else:
        player_turn(sym1)
        if check_win(sym1):
            game_over=True
            print("\nPlayer Wins")
        elif check_draw():
            game_over = True
            print("\nIt's a Draw!")
        else:
            computer_turn(symbol=sym2)
            if check_win(sym2):
                game_over=True
                print("\nComputer Wins")
            elif check_draw():
                game_over = True
                print("\nIt's a Draw!")
            
