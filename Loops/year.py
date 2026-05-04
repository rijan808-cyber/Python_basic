i=2000
c=0
while(i<=3000):
    if (i%400==0 or i%4==0 and i%100!=0):
        print(i)
        c=c+1
    i=i+1
print(f"The total number of leap year is {c}")