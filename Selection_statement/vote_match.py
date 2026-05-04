age= int(input(" Entre the age of a person: "))
match age:
    case age if(age>=18):
        print(" The person is eligible for voting ")
    case _:
        print(" The person is not eligible for voting ")