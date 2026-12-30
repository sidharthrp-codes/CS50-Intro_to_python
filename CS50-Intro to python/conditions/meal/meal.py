def main():
    time=str(input("What time is it?"))
    changedtime=convert(time)
    if changedtime>=7 and changedtime<=8:
        print("breakfast time")
    if changedtime>=12 and changedtime<=13:
            print("lunch time")
    if changedtime>=18 and changedtime<=19:
                print("dinner time")

def convert(time):
    hours, minutes = time.split(":")
    m=int(minutes)/60
    h=int(hours)
    time=h+m
    return time



if __name__ == "__main__":
    main()

