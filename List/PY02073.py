import sys
input = sys.stdin.readline

def solve(n, x, y, z):
    dp = [0] * (n + 1)
    dp[1] = x

    for i in range(2, n + 1):
        dp[i] = dp[i - 1] + x

        if i % 2 == 0:
            dp[i] = min(dp[i], dp[i // 2] + z)
        else:
            dp[i] = min(dp[i], dp[(i + 1) // 2] + z + y)

    return dp[n]

if __name__ == '__main__':
    test = int(input())

    for _ in range(test):
        n = int(input())
        x, y, z = map(int, input().split())

        print(solve(n, x, y, z))