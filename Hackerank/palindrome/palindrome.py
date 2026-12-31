word = input("Tell me your word: ").lower()

if word == word[::-1]:
    print("It's a palindrome")
else:
    print("Not a palindrome")