m,p,c,co,b=[int(x) for x in input("Enter the marks of math,physics,chemistry,computer,bio: ").split()]
Total=m=p+c+co+b
percentage=Total/500*100
print(f"The total is {Total} and the percentage {percentage}")