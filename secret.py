secret=7
tries_used=0
max_tries=4
while tries_used<max_tries:
	guess=int(input("guess a number: "))
	tries_used+=1
	if guess<0:
		print("Negative not allowed")
		continue
	if guess==secret:
		print("Correct!")
		break
	if guess<secret:
		print(f"Too low and {max_tries-tries_used}")
	else:
		print(f"Too high and {max_tries-tries_used}")
	print(f"Game Over and secret is {secret}")
