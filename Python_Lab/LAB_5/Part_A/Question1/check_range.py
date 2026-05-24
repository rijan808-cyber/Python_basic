r=int(input("Enter the range of number: "))
num=int(input("Enter any number: "))
for i in range(1,r+1):
    if(num==i):
        print(f"{num} is in given range")
        break
else:
    print(f"{num} is not in given range")