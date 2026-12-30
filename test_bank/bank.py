import sys
def main():
    n=str(input("Greeting:"))
    i=value(n)
    print(f"${i}")

def value(n):
    n=n.lower()
    if n.startswith("hello"):
        output=0
    elif n.startswith("h"):
        output=20
    else:
        output=100

    return output

if __name__ == "__main__":
    main()
