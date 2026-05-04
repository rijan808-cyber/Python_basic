l=(1,2,3,4,5,6,7,8,9,10)
l1=[x for x in l if x%2==0]
print(f'Old list: {l}')
print(f'Even list: {l}')
l2=[x**2 for x in l]
print(f'Squared list: {l2}')