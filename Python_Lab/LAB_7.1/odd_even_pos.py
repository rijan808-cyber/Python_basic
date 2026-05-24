text = "LearningPython"
print("Characters at even positions:")
for i in range(len(text)):
    if i % 2 == 0:
        print(text[i], end=" ")
print()
print("Characters at odd positions:")
for i in range(len(text)):
    if i % 2 != 0:
        print(text[i], end=" ")