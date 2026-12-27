age=int(input("please enter your age : "))
value_purchases=float(input("please enter value your Purchases : "))
if age<12:
	name_age="child"
elif age<=17:
	name_age="Teen"
else:
	name_age="Adult"
if age <12 or age>=60:
	discount=0.2	
elif value_purchases>=100:
	discount=0.1
else:
	discount=0
value_purchases_after_discount=value_purchases*(1-discount) #قيمة المشتريات بعد الخصم 
value_discount= value_purchases - value_purchases_after_discount#قيمة الخصم 
print(f"Your age group is {name_age} and discount is {discount:.2f} and value discount is {   value_discount:.2f} and value purchases after discount is {value_purchases_after_discount:.2f}")