import sys
from bisect import bisect_left, bisect_right

def solve(a):
    a.sort()
    seen = set(a)
    ans = 0

    for i in range(len(a) - 2):
        target = -a[i]

        if a[i + 1] + a[i + 2] > target:
            break

        if a[-2] + a[-1] < target:
            continue

        l = bisect_left(a, target - a[-1], i + 1)
        r = bisect_left(a, (target + 1) // 2, l)

        for y in a[l:r]:
            if target - y in seen:
                ans += 1

        if target % 2 == 0:
            k = bisect_right(a, target // 2, r) - r
            if k >= 2:
                ans += k - 1

    return ans

if __name__ == '__main__':
    data = iter(map(int, sys.stdin.buffer.read().split()))
    test = next(data)

    for _ in range(test):
        n = next(data)
        a = [next(data) for _ in range(n)]
        print(solve(a))