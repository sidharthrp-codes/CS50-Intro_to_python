
import re

def main():
    plate = str(input("Plate: "))
    if is_valid(plate):
        print("Valid")
    else:
        print("Invalid")


def is_valid(s):
    if len(s)>6 or len(s)<2:
        return False
    else:
        PLATE_RE=re.compile(r"[A-Za-z]{2,}(?:[1-9][0-9]*)?")
        match = bool(PLATE_RE.fullmatch(s))
        return match



if __name__ == "__main__":
    main()


