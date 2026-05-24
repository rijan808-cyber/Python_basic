list1 = [1, 2, 3, 4, 5]
list2 = [3, 4, 6, 7]
difference = []
for i in list1:
    if i not in list2:
        difference.append(i)
print("Difference between the two lists:", difference)