import sys
from bisect import bisect_left, bisect_right, insort

def cost(b, h):
    k = bisect_right(b, h)

    return (k * h - sum(b[:k])
            + sum(b[k:]) - (len(b) - k) * h)

def solve(n, a):
    left = []
    right = sorted(x + j for j, x in enumerate(a))

    limit = max(a) + n - 1
    ans = float('inf')

    for i, x in enumerate(a):
        right.pop(bisect_left(right, x + i))
        insort(left, x - i)

        lo = max(i + 1, n - i)
        hi = limit

        while lo < hi:
            mid = (lo + hi) // 2

            cnt = (bisect_right(left, mid - i)
                   + bisect_right(right, mid + i))

            if cnt * 2 >= n:
                hi = mid
            else:
                lo = mid + 1

        h = lo

        steps = cost(left, h - i) + cost(right, h + i)

        ans = min(ans, steps)

    return ans

if __name__ == '__main__':
    data = list(map(int, sys.stdin.buffer.read().split()))

    n = data[0]
    a = data[1:]

    print(solve(n, a))