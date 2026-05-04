n=int(input(" Enter any number: "))
p=n
rev=0
while n>0:
    R=n%10
    rev=rev*10+R
    n=n//10
if(rev==p):
    print("Palindrome")
else:
    print("Not Palindrome")