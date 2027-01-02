if __name__ == '__main__':
    num = input()
    k = int(input())
    
    if len(num) % 2 == 1:
        num = num[0:len(num) - 1]
    seen = {}
    
    for i in range(0, len(num), 2):
        tmp = int(num[i:i+2])
        seen[tmp] = seen.get(tmp, 0) + 1
    
    b = dict(sorted(seen.items(), key = lambda x : (x[0])))
    
    check = False
    for key, value in b.items():
        if value >= k:
            check = True
            print(key, value)
    
    if not check:
        print("NOT FOUND")