import sys
from bisect import bisect_left

input = sys.stdin.readline

MAX = 2 * 10**7
primes = [2, 3, 5, 7, 11, 13, 17, 19, 23]
ds = []

def sinh(i, n, soUoc, maxMu):
    ds.append((n, soUoc))

    if i == len(primes):
        return

    for mu in range(1, maxMu + 1):
        n *= primes[i]

        if n > MAX:
            break

        sinh(i + 1, n, soUoc * (mu + 1), mu)


if __name__ == '__main__':
    sinh(0, 1, 1, 24)

    ds.sort()

    ans = []
    best = 0

    for n, soUoc in ds:
        if soUoc > best:
            ans.append(n)
            best = soUoc

    test = int(input())

    for _ in range(test):
        x = int(input())
        print(ans[bisect_left(ans, x)])