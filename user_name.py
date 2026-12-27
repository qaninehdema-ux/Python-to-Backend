import random
import string
name=list(input("please enter your name: "))
length=int(input("please enter length of the username: "))
numbers=int(input("please enter number of digits"))
symbols=int(input("please enter number of symbols: "))

if length==symbols+numbers+len(name):
    number=random.choices(string.digits,k=numbers)
    symbol=random.choices(string.punctuation,k=symbols)
    user_names=number+symbol+name
    random.shuffle(user_names)
    my_name=" ".join(user_names)
    print(my_name)
else:
    print("Invalid choice")