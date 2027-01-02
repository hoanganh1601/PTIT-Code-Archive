import sys
from functools import lru_cache
from math import isqrt

input = sys.stdin.readline

LIMIT = isqrt(10**7)

prime = [False, False] + [True] * (LIMIT - 1)

for i in range(2, isqrt(LIMIT) + 1):
    if prime[i]:
        for j in range(i * i, LIMIT + 1, i):
            prime[j] = False

primes = [i for i in range(2, LIMIT + 1) if prime[i]]


@lru_cache(None)
def phi(m):
    res = m

    for p in primes:
        if p * p > m:
            break

        if m % p == 0:
            res -= res // p

            while m % p == 0:
                m //= p

    if m > 1:
        res -= res // m

    return res


def solve(a, b, c, d, m):
    if m == 1:
        return 0

    x = pow(a, b, m)

    if c <= 1 or d < 24:
        return pow(x, c ** d, m)

    t = phi(m)

    exponent = pow(c, d, t) + t

    return pow(x, exponent, m)


if __name__ == '__main__':
    test = int(input())

    for _ in range(test):
        a, b, c, d, m = map(int, input().split())

        print(solve(a, b, c, d, m))