x=int(input("Enter a number: "))
match x:
    case x if(x%5==0) and (x%6==0):
        print(f"The number {x} is exactly divisible by 5 and 6")
    case _:
        print(f"The number is {x} not exactly divisible by 5 and 6")