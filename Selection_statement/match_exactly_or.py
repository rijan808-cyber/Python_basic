x=int(input("Enter a number: "))
match x:
    case x if(x%5==0) or (x%6==0):
        print(f"The number {x} is divisible by 5 or 6")
    case _:
        print(f"The number {x} is not divisible by 5 or 6")