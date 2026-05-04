def avg(*n):
    s=0
    for i in n:
        s=s+i
    average=s/len(n)
    print(f"Average is {average}")
avg(10)
#avg()-->Error
avg(1,2,3,4,5,6,7,8,9)