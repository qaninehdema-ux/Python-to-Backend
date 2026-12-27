import random
sentence=input("enter sentence or sequence of punctuation: ").split()
def analyze_sequence():
    my_list=[]
    total=0
    if sentence!=[]:
        for word in sentence:
            if word.isdigit():
               total+=int(word)
            else:
                my_list.append(word)
                
        number=int(input("enter your length the code: "))
        while number<=0:
            number=int(input("enter your length the code: "))
            final_code="{}"
            if my_list!=[]:
                code=random.choices(my_list,k=number)
                random.shuffle(code)
                final_code=" ".join(code)
            print(f"total of number is {total} and count of  {len(my_list)} and final code is {final_code}")
analyze_sequence()
