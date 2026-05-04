n=int(input(" Enter any number: "))
l=len(str(n))
p=n
arm=0
while n!=0:
    R=n%10
    arm=arm+R**l
    n=n//10
if(arm==p):
    print("Armstrong")
else:
    print("Not Armstrong")