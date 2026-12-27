nationality=input("Are you Egyptian? type (yes) or (no):\n").lower()
if nationality=="yes":
	print("Good, that's the first step")
	age=input("Are you above 18? Type 'yes' or 'no' :\n")
	if age=="yes":
		print("You can get a card")
	else:
		print("sorry,Wait until he turns 18")
		print("please try again when you are 18")
else:
	print("Sorry, this servicd is only available to Eygptians.")