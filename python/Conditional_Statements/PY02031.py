import math
primes = [True] * 1001

def sieve():
    primes[0] = primes[1] = False
    for i in range(2, math.isqrt(1000) + 1):
        if primes[i]:
            for j in range(i * i, 1001, i):
                primes[j] = False

if __name__ == "__main__":
    n, m = map(int, input().split())
    sieve()
    
    arr = [list(map(int, input().split())) for _ in range(n)]
    for i in range(n):
        for j in range(m):
            print(int(primes[arr[i][j]]), end = " ")
        print()
    