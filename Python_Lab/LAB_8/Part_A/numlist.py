numList = [1, 3, 5, 5, 2]
#Sort the list
numList.sort()
print(f"After sorting: {numList}")
#Add 4
numList.append(4)
print(f"After adding 4: {numList}")
#Remove one duplicate
numList = list(set(numList))
print(f"After removing duplicate: {numList}")
#Insert 6
numList.append(6)
print(f"After inserting 6:{numList}")
#counting items
print(f"Number of items: {len(numList)}")