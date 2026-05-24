#Entering the selling price and buying price
sp=int(input("Enter the selling price: "))
cp=int(input("Enter the buying price: "))
#Checking the profit or loss
if(sp>cp):
    print("You have profit in trading of this item")
elif(cp>sp):
    print("You have loss in trading of this item")
else:
    print("You neither had profit or loss")