import sys
from bisect import bisect_left, bisect_right
from math import atan2


def possible(vec, k):
    rays = [(atan2(v, u), u, v) for u, v in vec if u or v]
    m = len(rays)

    if m < k + 2:
        return False

    rays.sort()

    for i in range(m):
        _, x, y = rays[i]
        j = (i + k + 1) % m
        _, u, v = rays[j]

        cross = x * v - y * u

        if cross > 0 or (cross == 0 and j > i and x*u + y*v > 0):
            return True

    return False


def solve(arr, n, k):
    if k > n - 3:
        return "NO"

    pts = [(float(x), float(y)) for x, y in arr]

    for i in range(n - 2):
        ax, ay = pts[i]

        vec = [(x - ax, y - ay) for x, y in pts]

        if 2 * k >= n and not possible(vec, k):
            continue

        data = [(u, v, u*u + v*v) for u, v in vec if u or v]

        for dx, dy in vec[i + 2::2]:
            if not dx and not dy:
                continue

            left, right = [], []
            base = 0

            for u, v, w in data:
                cross = dx * v - dy * u
                dot = w - dx * u - dy * v

                if cross > 0:
                    left.append(dot / cross)

                elif cross < 0:
                    right.append(dot / cross)

                elif dot < 0:
                    base += 1

            if not left and not right:
                return "NO"

            # Tất cả các điểm đồng viên
            if i == 0 and len(left) + len(right) == n - 2:
                t = left[0] if left else right[0]

                if left.count(t) + right.count(t) == n - 2:
                    return "YES" if k == 0 else "NO"

            need = k - base
            r = len(right)
            d = len(left) + r - need

            if need < 0 or d <= 0:
                continue

            left.sort()
            right.sort()

            candidates = left[-d:need + 1] + right[max(0, r - need - 1):d]

            for t in set(candidates):
                if bisect_left(left, t) + r - bisect_right(right, t) == need:
                    return "YES"

    return "NO"


if __name__ == '__main__':
    data = map(int, sys.stdin.buffer.read().split())
    out = []

    for _ in range(next(data)):
        n, k = next(data), next(data)
        arr = [(next(data), next(data)) for _ in range(n)]

        out.append(solve(arr, n, k))

    print('\n'.join(out))