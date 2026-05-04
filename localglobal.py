name="LBEF College"
def f1():
    name="Rijan Pariyar"
    print(f"Hello {name} Good Morning!!!")
    print(f"Hello {globals()['name']} Good Morning!!!")

def f2():
    name="Kanchan"
    print(f"Hello {name} Good Morning!!!")
    print(f"Hello {globals()['name']} Good Morning!!!")

f1()
f2()