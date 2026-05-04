s='Hello lbef, I am a law student am I able to get admission for IT courses like AI, CS, CE, Core etc.'
d={}
pos=0
for x in s:
    d[x.lower()]=d.get(x.lower(),pos)+1
print(d)
for x,y in d.items():
    print(f'{x} occurs {y} times')