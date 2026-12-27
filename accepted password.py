passwords = ["123", "pass_ok", "STOP", "admin2026", "ab", "secure_99"]
accepted=[]
for item in passwords:
	if item=="STOP":
		break
	if len(item)<6:
		continue
	if any(ch.isdigit() for ch in item):
		    accepted.append(item)
	else:
		continue
print(f"accepted is {accepted} and length of  accepted is {len(accepted)}")