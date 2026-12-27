name=input("please enter your name : ").lower().strip()
password=input("please enter your password : ").strip()
account_status=input("please enter account status active or locked : ").lower().strip()
if name=="" or len(password)<6:
    print("Invalid input format")
elif account_status=="locked":
    print("Account is locked")
elif account_status=="active":
    if name=="admin" and password=="python123":
        print("Login Successful")
    else:
        print("Incorrect name or password")