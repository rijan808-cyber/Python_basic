total_score = 0
count = 0
while True:
    name = input("Enter student name or end: ")
    if name.lower() == "end":
        break
    score = int(input("Enter exam score: "))

    if score >= 0 and score<= 100:
        total_score += score
        count += 1
    else:
        print("Invalid score! Not included in calculation")

if count > 0:
    average = total_score / count
    print("Class Average =", average)
else:
    print("No valid scores entered")