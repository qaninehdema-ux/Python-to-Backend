kwh = float(input("Enter the number of kilowatt-hours consumed: "))
if kwh < 0:
    print("The consumption value is incorrect.")
else:
    if kwh <= 100:
        bill = kwh * 0.5
    elif kwh <= 300:
        bill = (100 * 0.5) + ((kwh - 100) * 0.8)
    else:
        bill = (100 * 0.5) + (200 * 0.8) + ((kwh - 300) * 1.2)

    print(f"Total consumption in kilowatts is {kwh:.2f}")
    print(f"The total bill value is {bill:.2f}")
