weight=float(input("package weight in kilograms : "))
area_type=input("please enter area type Local or International : ").capitalize()
if area_type=="Local":
    if weight<=5:
        price=10
    else:
        price=10+(weight-5)*2
    print(f"package weight is {weight} and price is {price}")    
elif area_type=="International":
    if weight<=5:
        price=25
    else:
        price=25+(weight-5)*5
    print(f"package weight is {weight} and price is {price}")        
else:
    print("Sorry! Invalid choice")
    