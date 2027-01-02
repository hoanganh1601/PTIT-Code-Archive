import math

test = int(input())
for _ in range(test):
    n, m, k = map(int, input().split())
    a = list(map(int, input().split()))
    b = list(map(int, input().split()))
    c = list(map(int, input().split()))
    
    i, j, z = 0, 0, 0
    res = []
    while i < n and j < m and z < k:
        if a[i] == b[j] == c[z]:
            res.append(a[i])
            i += 1
            j += 1
            z += 1
        
        else:
            maxVal = max(a[i], b[j], c[z])
            if a[i] < maxVal:
                i += 1
            if b[j] < maxVal:
                j += 1
            if c[z] < maxVal:
                z += 1
    
    if res:
        print(*res)
    
    else:
        print("NO")