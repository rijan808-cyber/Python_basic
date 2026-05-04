x=int(input("Enter a number: "))
match x:
    case x if(x%2==0):
        print("The number %d is even" %x)
    case _:
        print("The number %d is odd" %x)