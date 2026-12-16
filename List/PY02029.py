if __name__ == '__main__':
    n, m = map(int, input().split())
    arr = list(map(int, input().split()))
    
    seen = {}
    for x in arr:
        seen[x] = seen.get(x, 0) + 1
    
    b = sorted(seen.items(), key = lambda x : (-x[1], x[0]))
    
    maxVal = b[0][1]
    
    for x, y in b:
        if y < maxVal:
            print(x)
            break
    
    else:
        print("NONE")