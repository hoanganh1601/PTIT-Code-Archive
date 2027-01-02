from collections import defaultdict
from math import isqrt


def sang(m):
    prime = [True] * (m + 1)
    prime[0] = prime[1] = False

    for i in range(2, isqrt(m) + 1):
        if prime[i]:
            for j in range(i * i, m + 1, i):
                prime[j] = False

    return prime


def solve(n):
    prime = sang(9 * len(n))
    dp = {(0, 0, 0): 1}

    for c in reversed(n):
        d = int(c)
        ndp = defaultdict(int)

        for (sx, sy, carry), ways in dp.items():
            for b in range(10):
                a = (d - 2 * b - carry) % 10
                new_carry = (a + 2 * b + carry) // 10

                ndp[sx + a, sy + b, new_carry] += ways

        dp = ndp

    return sum(ways for (sx, sy, carry), ways in dp.items()
               if carry == 0 and prime[sx] and prime[sy])


if __name__ == '__main__':
    n = input().strip()
    print(solve(n))