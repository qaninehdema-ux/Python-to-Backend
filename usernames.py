import random
import string
names=input("please enter the names separated by comma: ").split(", ")
number_digit=int(input("please enter number of digits: "))
number_punctuation=int(input("please enter number of punctuation: "))
for name in names:
    full_name=name.split()
    first=full_name[0]
    last=full_name[1]
    my_name=first[0]+last[0]
    the_name=list(".".join(my_name))
    digits=random.choices(string.digits,k=number_digit)
    punctuations=random.choices(string.punctuation,k=number_punctuation)
    user=the_name+digits+punctuations
    random.shuffle(user)
    user_name="".join(user)
    print(user_name)
    
