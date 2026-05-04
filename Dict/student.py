l=[]
for i in range(3):
    d={}
    name=input(f'Enter Student{i+1} name: ')
    age=int(input(f'Enter Student{i+1} age: '))
    email=input(f'Enter Student{i+1} email: ')
    d['name']=name
    d['age']=age
    d['email']=email
    l.append(d)
    print()
print(l,end=" ")