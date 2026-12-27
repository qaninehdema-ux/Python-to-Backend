distance_journey =float(input("please enter Distance of the journey in kilometers  : "))
average_km=float(input("The car's fuel consumption rate per 100 kilometers in liters  : : "))
number_liters=distance_journey*(average_km/100)
fuel_price=float(input("please enter price 1 liter : ")) 
total_cost_fuel=number_liters*fuel_price
print(f"the number of liter is {number_liters:.2f}\nthe total cost fuel is {total_cost_fuel:.2f}")