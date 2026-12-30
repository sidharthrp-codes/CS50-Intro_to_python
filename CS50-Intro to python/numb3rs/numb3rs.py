import re
import sys


def main():
    print(validate(input("IPv4 Address: ")))


def validate(ip):
    correct_number=r"(25[0-5]|2[0-4][0-9]|1[0-9]{2}|[1-9]?[0-9])"
    pattern = rf"^{correct_number}\.{correct_number}\.{correct_number}\.{correct_number}$"
    match = re.search(pattern, ip)
    if match:
        return True
    else:
        return False


if __name__ == "__main__":
    main()
