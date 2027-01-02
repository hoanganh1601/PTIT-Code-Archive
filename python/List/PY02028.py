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
    n = int(input())
    arr = list(map(int, input().split()))
    
    res = [x for x in arr if primes[x]]
    res.sort()
    
    i = 0
    for x in arr:
        if primes[x]:
            print(res[i], end = " ")
            i += 1
        else:
            print(x, end = " ")