a=int(input(" Enter 1st number: "))
b=int(input(" Enter the 2nd number: "))
c=int(input(" Enter the 3rd number: "))
if(a>b):
    if(a>c):
        print(f"{a} is greatest ")
    else:
        print(f"{c} is greatest ")
else:
    if(b>c):
        print(f"{b} is greatest ")
    else:
        print(f"{c} is greatest ")