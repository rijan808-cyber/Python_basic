a=int(input(" Enter 1st number: "))
b=int(input(" Enter 2nd number: "))
op=input(" Enter any arithmetic operator (+,-,*,/,**,//): ")
if (op=='+'):
    print(f"Addition of {a} and {b} is {a+b}")
elif(op=='-'):
    print(f"Subtraction of {a} and {b} is {a-b}")
elif(op=='*'):
    print(f"Multiplication of {a} and {b} is {a*b}")
elif(op=='/'):
    print(f"Division of {a} and {b} is {a/b}")
elif(op=='**'):
    print(f"{a} exponential {b} is {a**b}")
elif(op=='//'):
    print(f"Floor Division of {a} and {b} is {a//b}")
else:
    print("Invalid input")