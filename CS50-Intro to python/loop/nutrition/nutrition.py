fruits = {
    "apple": 130,
    "avocado": 50,
    "kiwifruit": 90,
    "pear": 100,
    "sweet cherries": 100,
}
def main():
    item = input("Item: ").strip().lower()
    if item in fruits:
        print(f"Calories: {fruits[item]}")


main()
