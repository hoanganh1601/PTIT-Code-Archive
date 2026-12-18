import sys
input = sys.stdin.readline

if __name__ == '__main__':
    n, k = map(int, input().strip().split())
    ds = {}
    
    for _ in range(n):
        s = input().strip().lower()
        tmp = ""
        for c in s:
            if c.isascii() and c.isalnum():
                tmp += c
            else:
                tmp += " "
        
        for x in tmp.split():
            ds[x] = ds.get(x, 0) + 1

    res = sorted(ds.items(), key = lambda x : (-x[1], x[0]))
    for x, y in res:
        if y >= k:
            print(x, y, sep = " ")