import sys
from math import comb

MOD = 10**9 + 7


def solve(n, k):
    dp = [0] * (k + 1)
    dp[0] = n

    for i in range(1, k + 1):
        s = (n + 1) ** (i + 1) - 1

        for j in range(i):
            s -= comb(i + 1, j) * dp[j]

        dp[i] = s // (i + 1)

    return dp[k] % MOD


if __name__ == '__main__':
    data = iter(map(int, sys.stdin.buffer.read().split()))
    test = next(data)

    for _ in range(test):
        n, k = next(data), next(data)

        print(solve(n, k))