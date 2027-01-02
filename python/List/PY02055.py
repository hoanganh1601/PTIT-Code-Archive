import math

primes = [True] * 1001

def sieve():
    primes[0] = primes[1] = False

    for i in range(2, math.isqrt(1000) + 1):
        if primes[i]:
            for j in range(i * i, 1001, i):
                primes[j] = False

if __name__ == '__main__':
    sieve()

    n, m = map(int, input().split())
    a = [list(map(int, input().split())) for _ in range(n)]

    ans = -1

    for i in range(n):
        for j in range(m):
            if primes[a[i][j]]:
                ans = max(ans, a[i][j])

    if ans == -1:
        print("NOT FOUND")
    else:
        print(ans)

        for i in range(n):
            for j in range(m):
                if a[i][j] == ans:
                    print(f"Vi tri [{i}][{j}]")