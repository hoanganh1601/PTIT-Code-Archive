from itertools import accumulate
from bisect import bisect_right
from array import array

primes = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47]

# Tích 7 số nguyên tố đầu tiên
M = 510510

ok = bytearray([1]) * (M + 1)
ok[0] = 0

for p in primes[:7]:
    for j in range(p, M + 1, p):
        ok[j] = 0

pref = array('I', accumulate(ok))


def count(x, k):
    if x == 0 or k == 0:
        return x

    if x <= primes[k - 1]:
        return 1

    if k == 7:
        return (x // M) * pref[M] + pref[x % M]

    p = primes[k - 1]

    return count(x, k - 1) - count(x // p, k - 1)


while True:
    s = input().strip()
    if s == '-1':
        break

    left, right = map(int, s.split())
    n = int(input())

    k = bisect_right(primes, n)

    ans = count(right, k) - count(left - 1, k)

    print(ans)