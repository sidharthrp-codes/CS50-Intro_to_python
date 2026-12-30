expression=str(input("Expression:"))
x, y, z = expression.split(" ")
if y==("+"):
    output=int(x)+int(z)
    print(float(output))
if y==("-"):
    output=int(x)-int(z)
    print(float(output))
if y==("*"):
    output=int(x)*int(z)
    print(float(output))
if y==("/"):
    output=int(x)/int(z)
    print(float(output))

