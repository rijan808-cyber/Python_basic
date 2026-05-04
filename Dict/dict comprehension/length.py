t=('Nepal','India','Bhutan','Russia','Egypt','England','Malasiya')
v={'a','e','i','o','u'}
d={x[0]:len(x) for x in t if x[0].lower() in v}
print(d)