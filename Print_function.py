# 1. print message
print("Message")

# 2. print value
a=8
print(a)

# 3. print message + value
print("The value of a is ",a)

# 4. print with end attribute
print("Hello", end=" ") 
print("Maitidevi", end=" ")
print("Rijan")

# 5. print with sep attribute
a=10
b=20
c=30
print(a,b,c, sep=",")

# 6. print with format specifier/modifier (%d, %s, %f)
name="Rijan pariyar"
age=17
fees=10.8
print("My name is %s, My age is %d and i have given total fees is %f to this college"% (name, age, fees))

print("Hello %s"% name)

a=22/7
b=10/3
print("%f" %a)
print("%.2f" %b)

# 7. print with f string
name="Rijan Pariyar"
friend="Sanjay Kumar Shrestha"
salary=500000
print(f"Hello {name} your salary {salary} is just credited in your account and your friend {friend} is waiting for you infront oftaj Hotel")