import sys
from bisect import bisect_left
from itertools import chain, islice


def solve(n, data):
    L = list(islice(data, n))

    stack = []
    dp = []

    water = 0
    prev = -1

    for x in L:
        h = next(data)

        width = x - prev
        water += (width - 1) * h

        while stack and stack[-1][0] <= h:
            old_h, old_width = stack.pop()

            water += (h - old_h) * old_width
            width += old_width

        stack.append((h, width))
        dp.append(water)

        prev = x

    return dp


if __name__ == '__main__':
    data = map(int, chain.from_iterable(map(bytes.split, sys.stdin.buffer)))

    write = sys.stdout.write
    test = next(data)

    for _ in range(test):
        n = next(data)
        dp = solve(n, data)

        q = next(data)

        last = dp[-1] if dp else 0
        full = str(n)

        while q > 0:
            size = min(q, 8192)

            ans = [
                full if k > last else str(bisect_left(dp, k))
                for k in islice(data, size)
            ]

            write('\n'.join(ans) + '\n')
            q -= size