ch=input("Enter any character to search: ")
s="Lbef is the first it college of nepal"
status=0
pos=-1
while True:
    pos=s.find(ch,pos+1,len(s)-1)
    if pos==-1:
        break
    print(f"{ch} occurs of index {pos}")
    status=1
if status==0:
    print("e is not available in the given string")