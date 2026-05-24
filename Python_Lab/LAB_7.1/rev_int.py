s="Learning Python is very Easy"
print(s)
rev=""
words=s.split()
for x in words:
    rev = rev + x[::-1] + " "
final="".join(rev)
print(final)