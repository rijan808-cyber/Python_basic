n=int(input(" Enter any number: "))
p=n
sum=0
while n>0:
    R=n%10
    sum=sum+R
    n=n//10
print(f"Sum of the digit of {p} is {sum}")