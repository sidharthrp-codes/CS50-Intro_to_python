import sys

input_1=str(input("Word 1:"))
input_2=str(input("word 2:"))
dict={}
for i in input_1:
    if not i in dict:
        dict[i]=1
    else:
        dict[i]+=1
for j in input_2:
    if not j in dict:
        sys.exit("This is not an Anagram")
    else:
        dict[j]-=1
        if dict[j]==0:
            dict.pop(j)
if len(dict)==0:
    print("This is an Anagram")


    