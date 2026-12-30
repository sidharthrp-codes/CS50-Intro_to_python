import random


def main():
    level=get_level()


    grades=0
    prob_count=0
    while prob_count<10:
        x=generate_integer(level)
        y=generate_integer(level)
        prob_count=prob_count+1
        wrong_count=0
        while wrong_count<3:
            try:
                sum_equation=int(input(f"{x} + {y} = "))
                if sum_equation!=x+y:
                    print("EEE")
                    wrong_count=wrong_count+1

                    continue
                else:
                    grades=grades+1
                    break
            except ValueError:
                print("EEE")
                wrong_count=wrong_count+1
                continue

        if wrong_count==3:
            z=x+y
            print(f"{x} + {y} = {z}")
    print(f"Score:{grades}")



def get_level():
    while True:
        try:
            level = int(input("Level:"))
            if level>0 and level<=3:
                return level
            if level<0 or level>3:
                continue
        except ValueError:
             pass


def generate_integer(level):


    if level==1:
        return random.randint(0, 9)

    elif level==2:
        return random.randint(10, 99)

    else:
       return random.randint(100, 999)












if __name__ == "__main__":
    main()
