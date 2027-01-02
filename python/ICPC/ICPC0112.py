import math
from bisect import bisect_left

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

    for p in range(2, MAX - 5):
        if primes[p] and primes[p + 6]:
            if primes[p + 2]:
                ds.append(p + 6)
            if primes[p + 4]:
                ds.append(p + 6)

    test = int(input())

    for _ in range(test):
        n = int(input())
        print(bisect_left(ds, n))