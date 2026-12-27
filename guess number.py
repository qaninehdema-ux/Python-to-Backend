number=int(input("please guess a number :\n"))
correct_number=7
if number==correct_number:
	print("you guess is true")
else:
	print(f"you guess {number}, but the correct number is {correct_number}")