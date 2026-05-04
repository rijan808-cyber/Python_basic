print("1. Addition")
print("2. Sudtraction")
print("3. Multiplication")
print("4. Division")
print("5. Exponential")
print("6. Floor Division")
print("7. Reminder")
ch=int(input("Enter Your Choice: "))
match ch:
    case 1:
        a=int(input("Enter 1st number: "))
        b=int(input("Enter 2nd number: "))
        print(f"Addition of {a} and {b} is {a+b}")
    case 2:
        a=int(input("Enter 1st number: "))
        b=int(input("Enter 2nd number: "))
        print(f"Subtraction of {a} and {b} is {a-b}")
    case 3:
        a=int(input("Enter 1st number: "))
        b=int(input("Enter 2nd number: "))
        print(f"Multiplication of {a} and {b} is {a*b}")
    case 4:
        a=int(input("Enter 1st number: "))
        b=int(input("Enter 2nd number: "))
        print(f"Division of {a} and {b} is {a/b}")
    case 5:
        a=int(input("Enter 1st number: "))
        b=int(input("Enter 2nd number: "))
        print(f"Exponential of {a} by {b} is {a**b}")
    case 6:
        a=int(input("Enter 1st number: "))
        b=int(input("Enter 2nd number: "))
        print(f"Floor Division of {a} and {b} is {a//b}")
    case 7:
        a=int(input("Enter 1st number: "))
        b=int(input("Enter 2nd number: "))
        print(f"Reminder of {a} and {b} is {a%b}")
    case _:
        print("Invalid choice.... please enter a choice from [1-7]")