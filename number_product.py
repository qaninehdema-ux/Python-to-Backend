stock = [10, 0, 5, 2, 8, 1]
while True:
	number_product=int(input("enter number of product between 1 a nd length of stocks or 0 to exit: "))
	if number_product==0:
		break
	if number_product>len(stock) or number_product<0:
		print("Invalid Choice")
		continue
	idx=number_product-1
	if stock[idx]==0:
		print("Out of stock")
		continue
	stock[idx]-=1
	print(f"The payment has been confirmed {number_product} and stock is {stock[idx]}")
	if sum(stock)==0:
		print("Warehouse empty")
		break
print(f"stock is {stock} and total stock is {sum(stock)}")