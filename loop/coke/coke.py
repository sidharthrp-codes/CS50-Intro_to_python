
a=50



while a>0:
    #input(f"Amount Due: {a}")
    i=int(input(f"Amount Due: {a}\n Insert Coin:"))
    if i == 25 or i==10 or i==5:
        a=a-i

        if a<i:
            o=a*(-1)
            print(f"Change Owed: {o}")







