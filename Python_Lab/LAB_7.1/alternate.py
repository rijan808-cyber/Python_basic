s1 = "Ravi"
s2 = "Teja"
result = ""
i = 0
while i < len(s1) or i < len(s2):
    if i < len(s1):
        result = result + s1[i]
    if i < len(s2):
        result = result + s2[i]
    i += 1
print(result)