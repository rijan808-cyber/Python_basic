num=int(input("Enter the range of number: "))
print("The odd numbers upto range are: ")
for num in range(1,num+1):
    if(num%2!=0):
        print(num ,end=" ")