import random
def my_fun():
	if action=="put":
		action
	elif action=="take":
		action
		collected+=1
	else:
		action
actions=["put","take","move","pass"]
num=int(input("please enter length of the path: "))
while num<3:
    num=int(input("Enter corridor length (>= 3): "))
position=1 
step=0
collected=0
while position<num:
    position+=1
    step+=1
    action=random.choice(actions)
    my_fun()
    print(f"Step  {step} (pos {position}) :  action -> {vaction} | collected : {collected} ")
if collected==num*0.5: 
    resualt="Collected items are half the corridor length."
elif collected> num*0.5:
    resualt="Collected items are geater than half the corridor length."
else:
    resualt="Collected items are less than half the corridor length. "
print(f"\n ---Summary ---") 
print(f"Total steps: {step}")     
print(f"Collected items: {collected}")  
print(f"Resualt: {resualt}")
    