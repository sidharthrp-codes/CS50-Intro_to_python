def main():
    user_input=str(input("Input :"))
    output=shorten(user_input)
    print(f"Output : {output}")


def shorten(input):
    output=""
    for i in input:
        if(not(i.lower()=="a" or i.lower()=="e" or i.lower()=="i" or i.lower()=="o" or i.lower()=="u")):
            output=output+i;
    return output


if __name__ == "__main__":
    main()









