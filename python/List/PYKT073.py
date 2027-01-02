import sys
input = sys.stdin.readline

if __name__ == '__main__':
    n = int(input())
    a = [len(input().split()) for _ in range(n)]

    ds = []
    i = 0

    while i < n:
        if a[i] == 7:
            ds.append(2)
            i += 4
        else:
            ds.append(1)
            while i < n and a[i] == 6:
                i += 2

    print(len(ds))
    for x in ds:
        print(x)