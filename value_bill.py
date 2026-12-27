value_bill=float(input("please enter orginal  bill value  : "))
Tip_percentage=float(input("please enter tip precentage required : "))
number_person=int(input("please enter Number of people who will share the bill : "))
value_percentage=value_bill*(Tip_percentage/100)
total_bill=value_bill+value_percentage
Amount_paid_for_person=total_bill/number_person
print(f"value tip percentage is {value_percentage:.2f}\nthe total bill is {total_bill:.2f}\namount paid by each person is {Amount_paid_for_person:.2f}")