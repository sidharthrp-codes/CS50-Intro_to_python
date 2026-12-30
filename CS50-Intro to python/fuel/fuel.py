hi=True




while hi:
    A_Of_Fuel=str(input("Fraction:"))



    try:
        x,y=A_Of_Fuel.split("/")
        letx=int(x)
        lety=int(y)
        if letx<0 or lety<0:
            continue
        if letx>lety:
            continue
        Fuel_level=(letx/lety)*100
        if Fuel_level==0 or Fuel_level==1:
            print("E")
        elif Fuel_level==100 or Fuel_level==99:
            print("F")
        else:
            print(f"{round(Fuel_level)}%")
        hi=False
    except ValueError:
        hi=True


    except ZeroDivisionError:
        hi=True
