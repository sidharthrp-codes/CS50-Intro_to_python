if __name__ == '__main__':
    n = int(input())
    arr = map(int, input().split())
    h=-100
    s_h=-100
    
    for i in arr:
        if i>h:
            s_h=h
            h=i
        if s_h<i and i<h:
            s_h=i
    
    print(s_h)
        
