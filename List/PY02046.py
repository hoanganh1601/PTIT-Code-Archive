import math

primes = [True] * 500001
def sieve():
    primes[0] = primes[1] = False
    for i in range(2, math.isqrt(500000) + 1):
        if primes[i]:
            for j in range(i * i, 500001, i):
                primes[j] = False

if __name__ == '__main__':
    sieve()
    n = int(input())
    a = list(map(int, input().split()))

    b = list(dict.fromkeys(a))
    total = sum(b)
    
    left = 0
    for i in range(len(b) - 1):
        left += b[i]
        right = total - left
        
        if primes[right] and primes[left]:
            print(i)
            break
    else:
        print("NOT FOUND")