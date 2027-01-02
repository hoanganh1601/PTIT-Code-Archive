import sys
from functools import lru_cache
from operator import mul

MOD = 10**9 + 7

def multiply(A, B):
    cols = list(zip(*B))

    return [[sum(map(mul, row, col)) % MOD for col in cols]
            for row in A]

def attack(mask, d):
    return (mask << d) | (mask >> d)

@lru_cache(None)
def power(m, k):
    if k == 0:
        masks = range(1 << m)

        states = [(a, b) for a in masks for b in masks
                  if (attack(a, 2) & b) == 0]

        return [[int(b == c and (attack(a, 1) & d) == 0)
                 for c, d in states] for a, b in states]

    A = power(m, k - 1)

    return multiply(A, A)

def solve(m, n):
    size = len(power(m, 0))

    dp = [[1] + [0] * (size - 1)]

    k = 0

    while n:
        if n & 1:
            dp = multiply(dp, power(m, k))

        n >>= 1
        k += 1

    return sum(dp[0]) % MOD

if __name__ == '__main__':
    input = sys.stdin.buffer.readline

    test = int(input())

    for _ in range(test):
        m, n = map(int, input().split())

        print(solve(m, n))