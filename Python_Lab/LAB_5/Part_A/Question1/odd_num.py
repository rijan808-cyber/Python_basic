num=int(input("Enter the range of number: "))
print("The odd numbers upto range are: ")
i=1
while(i<=num):
    if(i%2!=0):
        print(i ,end=" ")
    i=i+1