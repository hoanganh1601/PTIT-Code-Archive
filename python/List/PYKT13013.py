import sys
input = sys.stdin.readline

MOD = 10**9 + 7

if __name__ == '__main__':
    n, m, k = map(int, input().split())

    row = {}
    col = {}

    for _ in range(k):
        op, x, y = input().split()
        x, y = int(x), int(y)

        if op == 'R':
            row[x] = row.get(x, 1) * y % MOD
        else:
            col[x] = col.get(x, 1) * y % MOD

    sum_row = n
    sum_col = m

    offset = m * n * (n - 1) // 2
    index = m * (m + 1) // 2

    for i, val in row.items():
        sum_row += val - 1
        offset += (i - 1) * m * (val - 1)

    for j, val in col.items():
        sum_col += val - 1
        index += j * (val - 1)

    ans = offset * sum_col + sum_row * index

    print(ans % MOD)