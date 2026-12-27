import random
import string
sentence=input("please enter sentence seperated by comma: ").split()
print(len(sentence))
print(" ".join(sentence[:2]))
print(" ".join(sentence[-2:]))
letter=random.choices(string.ascii_letters,k=1)
digits=random.choices(string.digits,k=2)
code=letter+digits
final_code="".join(code)
my_code=" - ".join(sentence)
print(my_code+" - "+final_code)