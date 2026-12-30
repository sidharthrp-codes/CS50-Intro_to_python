n=str(input())

def convert(input):
    #output=input

    if ":)" in input:
        input= input.replace(":)","🙂")
    if ":(" in input:
        input= input.replace(":(","🙁")

    return input

print(convert(n))
