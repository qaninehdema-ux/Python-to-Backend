mark=float(input("please enter your mark between 0 and 100 : "))
if mark<0 or mark>100:
    print("Sorry! The grade is invalid.")
else:
    if mark>=90:
        Assessment="A"
    elif mark>=80:
        Assessment="B"
    elif mark>=70:
        Assessment="C"
    elif mark>=60:
        Assessment="D"
    else:
        Assessment="E"
    if mark>=60: 
         degree="successful"       
    else:
 	     degree="Failure"
    print(f"the mark is {mark} and the  Assessment is {Assessment} and the degree is {degree}")