import math

MAX = 10**6
primes = [True] * (MAX + 1)

def sieve():
    primes[0] = primes[1] = False
    for i in range(2, math.isqrt(MAX) + 1):
        if primes[i]:
            for j in range(i * i, MAX + 1, i):
                primes[j] = False

if __name__ == '__main__':
    sieve()
    ds = []

    for i in range(13, MAX, 2):
        if primes[i]:
            rev = int(str(i)[::-1])
            if i < rev and primes[rev]:
                ds.append((i, rev))

    test = int(input())

    for _ in range(test):
        n = int(input())
        res = []

        for x, y in ds:
            if x >= n:
                break
            if y < n:
                res.append(f"{x} {y}")

        print(" ".join(res))