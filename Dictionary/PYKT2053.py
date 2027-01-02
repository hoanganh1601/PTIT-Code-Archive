import sys
from collections import defaultdict


def build(arr):
    dp = {(0, 0): 1}

    for x in arr:
        ndp = defaultdict(int)

        for (s1, s2), cnt in dp.items():
            ndp[s1 + x, s2] += cnt
            ndp[s1, s2 + x] += cnt
            ndp[s1, s2] += cnt

        dp = ndp

    return dp


def solve(a):
    total = sum(a)

    if len(a) < 3 or total % 3 != 0:
        return 0

    target = total // 3

    if max(a) > target:
        return 0

    mid = len(a) // 2

    left = build(a[:mid])
    right = build(a[mid:])

    ans = 0

    for (s1, s2), cnt in left.items():
        ans += cnt * right.get((target - s1, target - s2), 0)

    return ans


if __name__ == '__main__':
    data = iter(map(int, sys.stdin.buffer.read().split()))
    test = next(data)

    for _ in range(test):
        n = next(data)
        a = [next(data) for _ in range(n)]

        print(solve(a))