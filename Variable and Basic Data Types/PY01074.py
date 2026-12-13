import math
import sys

MAXN = 2 * 10**6
prime = [0] * (MAXN + 1)

def init():
    for i in range(2, math.isqrt(MAXN) + 1):
        if prime[i] == 0:
            for j in range(i * i, MAXN + 1, i):
                if prime[j] == 0:
                    prime[j] = i

    for i in range(2, MAXN + 1):
        if prime[i] == 0:
            prime[i] = i

init()
input = sys.stdin.buffer.readline
n = int(input())
res = 0

for _ in range(n):
    num = int(input())

    while num > 1:
        res += prime[num]
        num //= prime[num]

print(res)
