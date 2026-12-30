import inflect
p = inflect.engine()

names=[]
while True:
    try:
        n=input("Name: ")
        names.append(n)
    except EOFError:
        print()
        break


print(f"Adieu, adieu, to {p.join(names)}")
