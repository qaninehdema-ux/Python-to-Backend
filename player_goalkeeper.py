import random
print("welcome in our game")
press=input("please press enter or help : ").lower()
if press=="help":
    print("""\t=======PENALTY SHOOTOUT RULES=======
\t1) Choose your shot: Left, Center, or Right
\t2) The goalkeeper picks a direction randomly
\t3) Same direction  -> Keeper saves the ball!
\t4) Different way -> You score a GOAL!
""")
choice=["Left","Center","Right"]
choose_player=input("please enter your choose direction : ").strip().capitalize()
choose_jump_computer=random.choice(choice).strip()
if choose_player not in choice:
    print("Invalid choice!")
else:
    if choose_player=="Left":
        my_choice="⬅️ ⬅️ "
    elif choose_player=="Center":
       my_choice= "⬆️ ⬆️"
    else :
        my_choice="➡️ ➡️"
    if choose_jump_computer=="Left":
        computer_choice="⬅️ ⬅️ "
    elif choose_jump_computer=="Center":
        computer_choice="⬆️ ⬆️"
    else:
        computer_choice="➡️ ➡️"
    print(f"The direction of the player's shot is {choose_player} and the direction of the goalkeeper's jump is {choose_jump_computer}\nchoice player is {my_choice}\ncomputer _choice is {computer_choice}")
    if choose_player==choose_jump_computer:
        print("The goalkeeper saved the ball")
    else:
        print(f"You scored a goal and The direction of the player's shot is {choose_player} and the direction of the goalkeeper's jump is {choose_jump_computer}")
        