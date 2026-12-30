import random
level=0
while True:
     try:
          level = int(input("Level: "))
          break
     except ValueError:
          pass

aim = random.randint(1, level)
while True:
    try:
        guess = int(input("Guess: "))
        if guess<=0:
             continue
        if guess < aim:
                print("Too small!")
        elif guess > aim:
                print("Too large!")
        else:
            print("Just right!")
            break

    except ValueError:
        print()
        pass




