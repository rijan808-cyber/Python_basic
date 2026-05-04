s='missipiiese'
v={'a','e','i','o','u'}
s1={x for x in s if x.lower() in v}
print(f'set of unique vowel:{s1}')

#s='missipiiese'
#v={'a','e','i','o','u'}
#s1=set()
#for x in s:
#   if x.lower() in v:
#       s1.add(x.lower())
#print(f'Set of unique vowel:{s1}')