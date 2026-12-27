import random
players=int(input("please enter number of players: "))
names=input("please enter names of players: ").split(", ")
if players==len(names):
    random.shuffle(names)
    players_name=" - ".join(names)
    print(players_name)
else:
    print("Invalid input")