c=0
for n in range(50,1001):
    l=len(str(n))
    p=n
    arm=0
    while n!=0:
        R=n%10
        arm=arm+R**l
        n=n//10
    if(arm==p):
        print(p)
        c=c+1
print(f"Total number of armstrong is {c}")