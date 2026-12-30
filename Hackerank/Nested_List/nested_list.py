if __name__ == '__main__':
    dict={}
    for _ in range(int(input())):
        name = input()
        score = float(input())
        dict[name]=score
    second_lowest_val = sorted(set(dict.values()))[1]
    second_lowest_keys = [k for k, v in dict.items() if v == second_lowest_val]
    alphabetical = sorted(second_lowest_keys)
    for i in alphabetical:
        print(i)
    
