import math

MOD = 10**9 + 7
MAX = 10**6

primes = [True] * (MAX + 1)
ds = []

def sieve():
    primes[0] = primes[1] = False

    for i in range(2, math.isqrt(MAX) + 1):
        if primes[i]:
            for j in range(i * i, MAX + 1, i):
                primes[j] = False

    for i in range(2, MAX + 1):
        if primes[i]:
            ds.append(i)

def count(n, p):
    res = 0
    while n > 0:
        n //= p
        res += n
    return res

if __name__ == '__main__':
    sieve()

    test = int(input())

    for _ in range(test):
        a, b = map(int, input().split())

        ans = 1

        for p in ds:
            if p > b:
                break

            k = count(b, p) - count(a - 1, p)

            ans = ans * (2 * k + 1) % MOD

        print(ans)