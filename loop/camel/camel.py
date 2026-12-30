s=str(input("camelCase:"))
output=""

for i in s:
    if i.isupper():
        output=output+"_"+i.lower()
    else:
        output=output+i


print("snake_case:"+output)
