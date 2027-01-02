import sys
from math import gcd
input = sys.stdin.readline

def solve(n, k, s):
    cnt = 0
    tu = 0

    for i in range(n):
        if i > k and s[i - k - 1] == '1':
            cnt -= 1

        if s[i] == '1':
            tu += 2 * cnt + 1
            cnt += 1

    mau = n * n
    g = gcd(tu, mau)

    return f"{tu // g}/{mau // g}"

if __name__ == '__main__':
    test = int(input())
    res = []

    for _ in range(test):
        n, k = map(int, input().split())
        s = input().strip()

        res.append(solve(n, k, s))

    print('\n'.join(res))