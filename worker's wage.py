length=float(input("Please type Length:\n"))
width=float(input("Please type width:\n"))
cost=float(input("How much for 1 meter? :\n"))
area=length*width
price=area*cost
print(f"The total area is: {area}")
print("Give the guy: $ {}".format(price))