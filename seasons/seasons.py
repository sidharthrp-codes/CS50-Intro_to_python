from datetime import date
import inflect
import re
import sys

p = inflect.engine()


def main():
    user_input = input("Date of Birth: ").strip()
    try:
        birth_date = validate_date(user_input)
    except ValueError:
        sys.exit("Invalid Date")

    today = date.today()
    time_difference = today - birth_date

    print(convert_to_words(time_difference.days))


def validate_date(s):
    match = re.search(r"^(\d{4})-(\d{2})-(\d{2})$", s)
    if not match:
        raise ValueError("Invalid Date")

    year, month, day = map(int, match.groups())
    return date(year, month, day)


def convert_to_words(days):
    minutes = days * 24 * 60
    words = p.number_to_words(minutes, andword="")
    return f"{words.capitalize()} minutes"


if __name__ == "__main__":
    main()
