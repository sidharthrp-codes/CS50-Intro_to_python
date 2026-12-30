import random
import sys
from pyfiglet import Figlet


def main():
    figlet = Figlet()
    fonts = figlet.getFonts()

    # Case 1: No command-line arguments -> random font
    if len(sys.argv) == 1:
        font = random.choice(fonts)
        figlet.setFont(font=font)

    # Case 2: Two command-line arguments -> specific font
    elif len(sys.argv) == 3 and sys.argv[1] in ["-f", "--font"] and sys.argv[2] in fonts:
        figlet.setFont(font=sys.argv[2])

    # Case 3: Any other arguments -> exit with error message
    else:
        sys.exit("Invalid usage")

    text = input("Input: ")
    print("Output:")
    print(figlet.renderText(text))


if __name__ == "__main__":
    main()
