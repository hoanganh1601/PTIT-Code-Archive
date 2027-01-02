if __name__ == '__main__':
    n, m = map(int, input().split())
    a = [list(map(int, input().split())) for _ in range(n)]

    ans = max(map(max, a)) - min(map(min, a))
    pos = []

    for i in range(n):
        for j in range(m):
            if a[i][j] == ans:
                pos.append((i, j))

    if not pos:
        print("NOT FOUND")
    else:
        print(ans)
        for i, j in pos:
            print(f"Vi tri [{i}][{j}]")