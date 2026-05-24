s = "one two three four five six seven"
words = s.split()
result = ""
for i in range(len(words)):
    if i % 2 != 0:
        result = result + words[i][::-1]
    else:
        result = result + words[i]
    result = result + " "
print(result[:-1])