# Taking marks of 5 subject form user
math,phy,chem,com,bio=[int(x) for x in input("Enter the marks of math,physics,chemistry,computer,bio: ").split()]
# Finding the total of the marks given
Total=math+phy+chem+com+bio
# Finding the percentage 
percentage=Total/500*100
print(f"The total is {Total} and the percentage {percentage}%")