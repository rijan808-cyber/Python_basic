#Taking a year input from user
year=int(input("Enter a year: "))
#Checking if the year is leap year or not
if(year%400==0) or (year%4==0) and (year%100!=0):
    print("Entered year is a leap year")
else:
    print("Entered year is not a leap year")