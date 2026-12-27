import random
my_list=[]
tasks=input("please enter group of tasks seperated by comma: ").split(",")
for num in tasks:
	if num.strip():
	    my_list.append(num.strip())
print(len(my_list))
print(my_list[:2])
print(my_list[1:])
random.shuffle(my_list)
task=" -> ".join(my_list)
print(task)
if my_list!=[]:
	choice=random.choices(my_list,k=5)
    my_choice=", ".join(choice)
    print(my_choice)