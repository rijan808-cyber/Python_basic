#Taking basic salary of employee
basic=int(input("Enter the basic salary of an employee: "))
# Calculations
grade_pay = 2 * basic
da = 0.70 * basic
ta = 200
hra = 0.20 * basic

salary = grade_pay + da + ta + hra
#Displaying the final salary
print("The final salary of the employee is ",salary)