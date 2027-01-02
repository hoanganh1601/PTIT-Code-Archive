import sys
input = sys.stdin.buffer.readline

def solve():
    n, m, l = map(int, input().split())

    pre = [[0] * (m + 1) for _ in range(n + 1)]

    for i in range(1, n + 1):
        a = list(map(int, input().split()))
        s = 0

        for j in range(1, m + 1):
            s += a[j - 1]
            pre[i][j] = pre[i - 1][j] + s

    area = l * l

    for i in range(l, n + 1):
        res = []

        for j in range(l, m + 1):
            total = (pre[i][j]
                     - pre[i - l][j]
                     - pre[i][j - l]
                     + pre[i - l][j - l])

            res.append(str(total // area))

        print(" ".join(res))

if __name__ == '__main__':
    test = int(input())

    for _ in range(test):
        solve()