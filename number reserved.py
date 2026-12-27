seats = ["F", "B", "F", "F", "B", "F"]
number_reserved=seats.count("B")
while True:
    if "F" not in seats:
        print("The hall became full")
        break
    else:
        number_disk=int(input("enter number of disk between 1 and length of seats: "))
        if number_disk==0:
            break
        if number_disk<1 or number_disk > len(seats):
            print("Invalid Choice")
            continue
        if seats[number_disk-1]=="B":
            print(f"seat {number_disk} is already reserved")
        else:
            seats[number_disk-1]="B"
            print(f"The booking has been confirmed {number_disk}")
            number_reserved+=1
print(f"seats is {seats} and number disk reserved is {number_reserved}")            