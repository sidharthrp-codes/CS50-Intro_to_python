foods={
    "Baja Taco": 4.25,
    "Burrito": 7.50,
    "Bowl": 8.50,
    "Nachos": 11.00,
    "Quesadilla": 8.50,
    "Super Burrito": 8.50,
    "Super Quesadilla": 9.50,
    "Taco": 3.00,
    "Tortilla Salad": 8.00
}
total=0.0
hi=True
while hi:
    try:
        ITem=(input("Item:")).strip().title()
        if ITem in foods:
            total += foods[ITem]
            print(f"Total: ${total:.2f}")
        else:
            print(f"Did not find Item: {ITem}")
        continue
    except EOFError:
        hi=False
        print("")
        break



