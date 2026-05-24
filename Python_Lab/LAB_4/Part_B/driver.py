#Taking the details of driver
mar_stat=input("Is the driver married?(yes/no): ")
gender=input("Enter the gender of driver(M/F): ")
age=int(input("Enter the age of the driver: "))
#Checking if the driver is insured
if(mar_stat=="yes"):
    print("The driver is insured")
elif(mar_stat=="no"):
#for unmarried male
    if (gender == "M") and (age > 30):
        print("Driver is insured")
#for unmarried female   
    elif (gender == "F") and (age > 25):
        print("Driver is insured")
    else:
        print("Driver is not insured")
else:
    print("The driver is not insured")