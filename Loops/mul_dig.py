n=int(input(" Enter any number: "))
p=n
mul=1
while n>0:
    R=n%10
    mul=mul*R
    n=n//10
print(f"Product of the digit of {p} is {mul}")