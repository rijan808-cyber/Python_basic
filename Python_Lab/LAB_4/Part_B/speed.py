#Entering the speed
speed=float(input("Enter the speed of vehicle: "))
#Checking if the vehicle crossed speed limit
if(speed>110):
    print("You are fined 300")
else:
    print("You are under speed limit")