s = "B4A1D3"
alphabets = ""
digits = ""
for ch in s:
    if ch.isalpha():
        alphabets = alphabets + ch
    elif ch.isdigit():
        digits = digits + ch
alphabets = "".join(sorted(alphabets))
digits = "".join(sorted(digits))
print(alphabets + digits)