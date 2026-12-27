name=input("please enter name of product: ")
price=float(input("please enter price of product: "))
Quantity=int(input("please enter Quantity required: "))
tax=0.1
total_before_tax=price*Quantity
amount_tax=price*Quantity*tax
total_after_tax=price*Quantity*(tax+1)
print(f"product is {name} and price is {price} and Quantity is {Quantity} and total before tax is {total_before_tax} and total after tax {total_after_tax}")