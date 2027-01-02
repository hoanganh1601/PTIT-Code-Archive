def thuanNghich(n):
    s = str(n)
    return len(s) >= 2 and s == s[::-1]

if __name__ == '__main__':
    n, m = map(int, input().split())
    a = [list(map(int, input().split())) for _ in range(n)]

    ans = -1
    pos = []

    for i in range(n):
        for j in range(m):
            if thuanNghich(a[i][j]):
                if a[i][j] > ans:
                    ans = a[i][j]
                    pos = [(i, j)]
                elif a[i][j] == ans:
                    pos.append((i, j))

    if not pos:
        print("NOT FOUND")
    else:
        print(ans)
        for i, j in pos:
            print(f"Vi tri [{i}][{j}]")