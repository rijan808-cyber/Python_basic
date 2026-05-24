s = "a4b3c2"
result = ""
i = 0
while i < len(s):
    ch = s[i]
    count = int(s[i + 1])
    result = result + ch * count
    i += 2
print(result)