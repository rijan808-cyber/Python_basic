l=['India','Nepal','Austrslia','England','Norway','Pakistan','USA']
v=['A','E','I','O','U']
l2=[x for x in l if x[0] in v]
l3=[x for x in l if x[0] not in v]
print(l2)
print(l3)
l4=[{x:len(x)} for x in l]
print(l4)