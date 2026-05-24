s = "ABCABCABBCDE"
result = ""
processed = ""
for ch in s:
    if ch not in processed:
        count = 0
        for c in s:
            if c == ch:
                count += 1
        if result == "":
            result = ch + "-" + str(count)
        else:
            result = result + ", " + ch + "-" + str(count)
        processed = processed + ch
print(result)