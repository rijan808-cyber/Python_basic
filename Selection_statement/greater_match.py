x=int(input("Enter 1st number: "))
y=int(input("Enter 2nd number: "))
match (x>y):
    case True:
        print("%d is greater then %d" %(x,y))
    case _:
        print("%d is greater then %d" %(y,x))