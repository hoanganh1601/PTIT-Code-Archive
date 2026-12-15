from itertools import combinations
from bisect import bisect_left, bisect_right
import sys

def solve(arr, n, k):
    if k > n - 3:
        return "NO"

    for group in (arr[::2], arr[1::2]):
        for (ax, ay), (bx, by) in combinations(group, 2):
            dx = bx - ax
            dy = by - ay

            left, right = [], []
            base = 0

            for x, y in arr:
                u = x - ax
                v = y - ay

                cross = dx * v - dy * u
                dot = u * (x - bx) + v * (y - by)

                if cross > 0:
                    left.append(dot * 10**14 // cross)

                elif cross < 0:
                    right.append(dot * 10**14 // cross)

                elif dot < 0:
                    base += 1

            total = base + len(left) + len(right)

            if base > k or total - 1 < k:
                continue

            left.sort()
            right.sort()

            d = total - k

            for t in left[-d:] + right[:d]:
                cnt = base
                cnt += bisect_left(left, t)
                cnt += len(right) - bisect_right(right, t)

                if cnt == k:
                    return "YES"

    return "NO"


if __name__ == "__main__":
    data = map(int, sys.stdin.buffer.read().split())

    test = next(data)

    for _ in range(test):
        n = next(data)
        k = next(data)

        arr = [(next(data), next(data)) for _ in range(n)]

        print(solve(arr, n, k))