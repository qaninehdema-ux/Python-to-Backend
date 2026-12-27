import random
import string
names=input("please enter the names of a group of people: ").split(", ")
for name in names:
    full_name=name.split(" ")
    first=full_name[0]
    last=full_name[1]
    final_name=first[1]+last[1]
    digits=random.choices(string.digits,k=3)
    final=list(final_name)+digits
    random.shuffle(final)
    card="".join(final)
    print(card)