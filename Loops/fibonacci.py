n=int(input("Enter anyu positive number: "))
print(f"fibonacci series of number {n}")
first=0
second=1
print(first)
print(second)

i=3
while (i<=n):
    third=first+second
    print(third)
    first=second
    second=third
    i=i+1