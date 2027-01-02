import sys
from heapq import heapify, heappush, heappop

def solve(n, m, k, a, b, both, other):
    lo = max(0, 2*k - m, k - len(a),
             k - len(b), m - (n - len(both)))
    hi = min(m, len(both))

    if lo > hi:
        return -1

    a.sort()
    b.sort()
    both.sort()

    r = max(0, k - lo)

    total = sum(both[:lo]) + sum(a[:r]) + sum(b[:r])

    rest = a[r:] + b[r:] + other
    heapify(rest)
    chosen = []

    for _ in range(m - lo - 2*r):
        p = heappop(rest)
        total += p
        heappush(chosen, -p)

    ans = total

    for x in range(lo + 1, hi + 1):
        total += both[x - 1]

        if x <= k:
            heappush(chosen, -a[k - x])
            heappush(chosen, -b[k - x])

        p = -heappop(chosen)
        total -= p
        heappush(rest, p)

        while chosen and rest and -chosen[0] > rest[0]:
            old = -heappop(chosen)
            new = heappop(rest)

            total += new - old

            heappush(chosen, -new)
            heappush(rest, old)

        ans = min(ans, total)

    return ans

if __name__ == '__main__':
    data = iter(map(int, sys.stdin.buffer.read().split()))

    n, m, k = next(data), next(data), next(data)
    cost = [next(data) for _ in range(n)]

    mark = bytearray(n)

    for _ in range(next(data)):
        mark[next(data) - 1] |= 1

    for _ in range(next(data)):
        mark[next(data) - 1] |= 2

    groups = [[], [], [], []]

    for t, p in zip(mark, cost):
        groups[t].append(p)

    other, a, b, both = groups

    print(solve(n, m, k, a, b, both, other))