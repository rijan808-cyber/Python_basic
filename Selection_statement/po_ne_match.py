n=int(input("Enter any number: "))
match (n>0):
    case True:
        print(f"{n} is positive number ")
    case _:
        print(f"{n} is negative number ")