import random
import string
number_code=int(input("please enter number of codes: "))
length_code=int(input("please enter length of code: "))
number_uppercase=int(input("pleas enter number of uppercase: "))
number_digits=int(input("please enter number of digits: "))
if length_code==number_uppercase+number_digits:
    for i in range (number_code):
        letter_uppercase=random.choices(string.ascii_uppercase,k=number_uppercase)
        digits=random.choices(string.digits,k=number_digits)
        my_code=letter_uppercase+digits
        random.shuffle(my_code)
        code=" ".join(my_code)
        print(code)
else:        
   print("Invalid input")       