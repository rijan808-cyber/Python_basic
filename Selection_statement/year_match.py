x=int(input("Enter a year: "))
match x:
    case x if(x%400==0) or (x%4==0) and (x%100!=0):
        print(f"The year {x} is leap year")
    case _:
        print(f"The year {x} is not leap year")