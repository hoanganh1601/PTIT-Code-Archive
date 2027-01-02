import sys
from math import gcd
input = sys.stdin.buffer.readline

def solve(a, k):
    first = next(a)
    d = 0

    for x in a:
        d = gcd(d, x - first)

        if d == 1:
            return "YES"

    if d == 0:
        return "YES" if k == first else "NO"

    return "YES" if (k - first) % d == 0 else "NO"

if __name__ == '__main__':
    test = int(input())

    for _ in range(test):
        n, k = map(int, input().split())
        a = map(int, input().split())

        print(solve(a, k))