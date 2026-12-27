import random
import string
number_car=int(input("please enter number of car: "))
number_letter=int(input("please enter number of letter capital: "))
number_digit=int(input("please enter number of digits: "))
if number_car==number_letter+number_digit:
    letters=random.choices(string.ascii_uppercase,k=number_letter)
    digits=random.choices(string.digits,k=number_digit)
    final_number=letters+digits
    random.shuffle(final_number)
    number=" ".join(final_number)
    print(number)
else:
    print("Invalid input")