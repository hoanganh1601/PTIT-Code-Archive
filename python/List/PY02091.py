import sys
from collections import deque

input = sys.stdin.buffer.readline

huong = [(-1, -1), (-1, 0), (-1, 1),
         (0, -1),           (0, 1),
         (1, -1),  (1, 0),  (1, 1)]

def bfs(a, b, ds):
    q = deque([a])
    ds.remove(a)
    buoc = 0

    while q:
        for _ in range(len(q)):
            x, y = q.popleft()

            if (x, y) == b:
                return buoc

            for dx, dy in huong:
                v = (x + dx, y + dy)

                if v in ds:
                    ds.remove(v)
                    q.append(v)

        buoc += 1

    return -1

def solve():
    xa, ya, xb, yb = map(int, input().split())
    n = int(input())

    vach = [tuple(map(int, input().split())) for _ in range(n)]
    vach.sort()

    ds = set()
    x_cu = cuoi = -1

    for x, l, r in vach:
        if x != x_cu:
            x_cu, cuoi = x, -1

        for y in range(max(l, cuoi + 1), r + 1):
            ds.add((x, y))

        cuoi = max(cuoi, r)

    return bfs((xa, ya), (xb, yb), ds)

if __name__ == '__main__':
    for _ in range(int(input())):
        print(solve())