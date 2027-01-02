if __name__ == '__main__':
    m = int(input())
    v = int(input())
    t = int(input())
    d = input().strip()
    
    dis = v * t
    tmp = dis % m
    
    res = 0
    
    if d == 'C':
        res = tmp
    elif d == 'A':
        res = (m - tmp) % m
    
    print(res)
    