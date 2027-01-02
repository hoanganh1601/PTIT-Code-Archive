import sys
from array import array

MOD = 10**9 + 7

def solve(m, d, a, b):
    n = len(a)

    odd = [x for x in range(10) if x != d]
    digits = [odd if i % 2 == 0 else [d] for i in range(n)]

    if n > 1:
        digits[0] = [x for x in odd if x != 0]

    queries = [[] for _ in range(n)]
    ans = 0

    # Xử lý hai cận a và b
    for s, sign in [(b, 1), (a, -1)]:
        r = 0

        for i, c in enumerate(s):
            v = int(c)

            for x in digits[i]:
                if x < v:
                    queries[i].append((sign, (r * 10 + x) % m))

            if v not in digits[i]:
                break

            r = (r * 10 + v) % m

        else:
            if sign == 1 and r == 0:
                ans += 1

    # Quy hoạch động từ phải sang trái
    dp = 1
    p = 1

    size = 64 * m
    mask = (1 << size) - 1
    one = (1 << 64) - 1

    for i in range(n - 1, -1, -1):

        for sign, r in queries[i]:
            k = (-r * p) % m
            ans += sign * ((dp >> (64 * k)) & one)

        if i == 0:
            break

        t = sum(dp << (64 * (x * p % m)) for x in digits[i])

        dp = (t & mask) + (t >> size)

        if i % 20 == 0:
            vals = array('Q', dp.to_bytes(8 * m, sys.byteorder))
            dp = int.from_bytes(
                array('Q', (v % MOD for v in vals)),
                sys.byteorder
            )

        p = p * 10 % m

    return ans % MOD

if __name__ == '__main__':
    m, d, a, b = sys.stdin.read().split()
    print(solve(int(m), int(d), a, b))