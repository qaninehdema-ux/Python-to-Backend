Destination_name=input("please enter Destination name: ")
number_days=int(input("please enter number of days journey: "))
cost_night=float(input("please enter cost for night: "))
Average_expenditure=float(input("please enter Average daily food and transportation expenses: "))
Accommodation_cost=number_days*cost_night #كلفة الاقامة  
total_cost_food=number_days*Average_expenditure #كلفة الطعام والمواصلات
total_trip_cost=Accommodation_cost+total_cost_food #تكلفة الرحلة
average_cost_day=cost_night+Average_expenditure#متوسط الكلفة اليومية 
print(f"the Accommodation cost is {Accommodation_cost}\nthe total cost in trip  is {total_cost_food}\nthe total cost trip is {total_trip_cost}\naverage cost day is {average_cost_day}")