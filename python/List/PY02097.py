import sys
from bisect import bisect_left

B = 320

def insert(row, x, y):
    j = max(0, bisect_left(row, [(x + 1,)]) - 1)
    a = row[j]
    i = bisect_left(a, (x,))

    if i < len(a) and a[i][0] == x and a[i][1] <= y:
        return

    k = i
    while k < len(a) and a[k][1] >= y:
        k += 1

    a[i:k] = [(x, y)]

    # Loại các điểm không cần thiết ở khối tiếp theo
    while j + 1 < len(row):
        b = row[j + 1]

        if b[0][1] < y:
            break

        if b[-1][1] >= y:
            row.pop(j + 1)
        else:
            k = 0
            while b[k][1] >= y:
                k += 1
            del b[:k]
            break

    # Chia khối khi vượt kích thước
    if len(a) > 2 * B:
        row.insert(j + 1, a[B:])
        del a[B:]


def solve(points):
    levels = []

    for x, y in points:
        lo, hi = 0, len(levels)

        key = (x,)
        block_key = [key]

        while lo < hi:
            mid = (lo + hi) // 2
            row = levels[mid]

            u, v = row[0][0]

            if u < x and v >= y:
                j = bisect_left(row, block_key) - 1
                a = row[j]

                i = bisect_left(a, key) - 1
                u, v = a[i]

            if u < x and v < y:
                lo = mid + 1
            else:
                hi = mid

        if lo == len(levels):
            levels.append([[(x, y)]])
        else:
            insert(levels[lo], x, y)

    return len(levels)


if __name__ == '__main__':
    input = sys.stdin.buffer.readline

    n = int(input())
    points = (map(int, input().split()) for _ in range(n))

    print(solve(points))