count=0
for num in range(50, 201):
    if num > 1:
        for i in range(2, int(num**0.5) + 1):
            if num % i == 0:
                break
        else:
            print(num)
            count=count+1
print(f"The total number of prime number from 50 to 200 is {count}")