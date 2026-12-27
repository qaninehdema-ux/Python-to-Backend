import random
import string
length=int(input("please enter length verification code: "))
number_digits=int(input("please enter number of digits: "))
number_letters=int(input("please enter number of letters: "))
if length==number_digits+number_letters:
    letters=random.choices(string.ascii_uppercase,k=number_letters)
    digits=random.choices(string.digits,k=number_digits)
    verification_code=letters+digits
    random.shuffle(verification_code)
    final_code="".join(verification_code)
    print(final_code)
else:
    print("Invalid input")