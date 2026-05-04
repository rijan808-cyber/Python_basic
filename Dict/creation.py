#l=[1,2,3,4,5,6]
#d=dict(l)------->Error
l=[('name','rijan'),('age',17),('sem','1st')]
d=dict(l)
print(d)
l=[('name','rijan'),('age',17),('age',18)]
d=dict(l)
print(d)