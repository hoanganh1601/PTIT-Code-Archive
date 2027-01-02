def count(s, limit):
    dp = [0] * (limit + 1)
    dp[0] = 1

    for c in s:
        ndp = [0] * (limit + 1)

        for j in range(limit + 1):
            if dp[j] == 0:
                continue

            if c in '(?' and j < limit:
                ndp[j + 1] += dp[j]

            if c in ')?' and j > 0:
                ndp[j - 1] += dp[j]

        dp = ndp

    return dp[0]


def solve(s, k):
    n = len(s)

    if n % 2 or 2 * k > n:
        return 0

    return count(s, k) - count(s, k - 1)


if __name__ == '__main__':
    k = int(input())
    s = input().strip()

    print(solve(s, k))