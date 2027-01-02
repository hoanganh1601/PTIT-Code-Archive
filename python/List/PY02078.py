import sys
input = sys.stdin.readline

def solve(n, a, b):
    dp = [1] * n

    for i in range(n):
        for j in range(i):
            if a[j] < a[i] and b[j] > b[i]:
                dp[i] = max(dp[i], dp[j] + 1)

    return max(dp)

if __name__ == '__main__':
    test = int(input())

    for _ in range(test):
        n = int(input())
        a, b = [], []

        for i in range(n):
            x, y = map(float, input().split())
            a.append(x)
            b.append(y)

        print(solve(n, a, b))