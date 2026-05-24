#Enter the score
score=int(input("Enter the score of student: "))
#Checking the grades based on their score
if(score>=80):
    print("Grade A")
elif(score>=60) and (score<=79):
    print("Grade B")
elif(score>=40) and (score<=59):
    print("Grade c")
else:
    print("Grdae D")