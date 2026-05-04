t=[10,20,30,40,50]
t1=t
print(t)
print(t1)
print(f"Id of t: {id(t)}")
print(f"Id of t1: {id(t1)}")
print("=="*30)
t2=t.copy()
print(t)
print(t2)
print(f"Id of t: {id(t)}")
print(f"Id of t: {id(t2)}")