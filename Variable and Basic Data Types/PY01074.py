import sys
from math import isqrt
from itertools import islice

MAXN = 2 * 10**6


def sieve():
    prime = [2, 0] * (MAXN // 2)
    prime.append(2)
    prime[0] = 0

    for i in range(3, isqrt(MAXN) + 1, 2):
        if prime[i] == 0:
            start = i * i
            step = 2 * i
            cnt = (MAXN - start) // step + 1
            prime[start::step] = [i] * cnt

    return prime


def build_dp(dp):
    cache = list(range(100001))

    for i in range(2, MAXN + 1):
        p = dp[i]

        if p == 0:
            dp[i] = i
        else:
            s = p + dp[i // p]
            dp[i] = cache[s] if s <= 100000 else s

    return dp


def solve():
    input = sys.stdin.buffer
    n = int(input.readline())

    prime = sieve()
    nums = map(int, islice(input, n))

    if n < 150000:
        res = 0

        for x in nums:
            while x > 1:
                p = prime[x] if prime[x] else x
                res += p
                x //= p

        print(res)

    else:
        dp = build_dp(prime)
        print(sum(map(dp.__getitem__, nums)))


if __name__ == "__main__":
    solve()