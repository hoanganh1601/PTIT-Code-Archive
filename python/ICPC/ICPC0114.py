import math

def isPrime(n):
    if n < 2:
        return False
    for i in range(2, math.isqrt(n) + 1):
        if n % i == 0:
            return False
    return True

def check(s):
    total = 0

    for c in s:
        if c not in '2357':
            return False
        total += int(c)

    return isPrime(int(s)) and isPrime(int(s[::-1])) and isPrime(total)

if __name__ == '__main__':
    test = int(input())

    for _ in range(test):
        s = input().strip()
        print("Yes" if check(s) else "No")