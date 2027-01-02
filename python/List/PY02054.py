if __name__ == '__main__':
    n, m = map(int, input().split())
    a = [list(map(int, input().split())) for _ in range(n)]

    hang = set()
    cot = set()

    if n > m:
        for i in range(n - m):
            hang.add(2 * i)
    elif m > n:
        for j in range(m - n):
            cot.add(2 * j + 1)

    for i in range(n):
        if i in hang:
            continue

        for j in range(m):
            if j in cot:
                continue

            print(a[i][j], end=' ')
        print()