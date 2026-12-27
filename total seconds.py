seconds=int(input("please type number of secounds :\n"))
hour=seconds//3600
minutes=(seconds%3600)//60
second=(seconds)%60
print(f"This course is {hour} hour and {minutes} minutes and {second} second")