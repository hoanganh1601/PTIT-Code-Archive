import sys
input = sys.stdin.readline

MOD = 10**9 + 7


def solve(n, k, a):
    if k == 1:
        return 0

    a.sort()

    r = k - 1
    inv = [1] * (n - k + 1)

    ways = 1
    ans = a[r] - a[n - 1 - r]

    for i in range(r + 1, n):
        j = i - r

        if j > 1:
            inv[j] = MOD - (MOD // j) * inv[MOD % j] % MOD

        ways = ways * i * inv[j] % MOD

        ans += (a[i] - a[n - 1 - i]) * ways

    return ans % MOD


if __name__ == '__main__':
    n, k = map(int, input().split())
    a = list(map(int, input().split()))

    print(solve(n, k, a))