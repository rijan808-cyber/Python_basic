#taking three input number from user
a=int(input("Enter 1st number: "))
b=int(input("Enter 2nd number: "))
c=int(input("Enter 3rd number: "))
#Finding the largest number
if(a>b) and (a>c):
    print(f"{a} is the Largest number")
elif (b>a) and (b>c):
    print(f"{b} is the Largest number")
else:
    print(f"{c} is the Largest number")