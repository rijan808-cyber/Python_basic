ch=input("Enter any character: ")
if ch.isalnum():
    print(f"{ch} is alphanumeric")
    if ch.isalpha():
        print(f"{ch} is alphabet")
        if ch.islower():
            print(f"{ch} is lowercase")
        else:
            print(f"{ch} is uppercase")
    else:
        print(f"{ch} is digit")
elif ch.isspace():
    print(f"{ch} is space only")
else:
    print(f"{ch} is special character")