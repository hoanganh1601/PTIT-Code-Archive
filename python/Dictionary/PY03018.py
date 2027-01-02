import sys
from collections import deque
from array import array

input = sys.stdin.buffer.readline

def bfs(n, m, a):
    visited = [bytearray(m) for _ in range(n)]
    visited[0][0] = 1

    q = deque([(0, 0)])
    step = 0

    directions = [(1, 0), (0, 1), (1, 1)]

    while q:
        for _ in range(len(q)):
            i, j = q.popleft()

            if i == n - 1 and j == m - 1:
                return step

            for di, dj in directions:
                if i + di >= n or j + dj >= m:
                    continue

                k = abs(a[i][j] - a[i + di][j + dj])

                u = i + di * k
                v = j + dj * k

                if u < n and v < m and not visited[u][v]:
                    visited[u][v] = 1
                    q.append((u, v))

        step += 1

    return -1


if __name__ == '__main__':
    test = int(input())

    for _ in range(test):
        n, m = map(int, input().split())
        a = [array('H', map(int, input().split())) for _ in range(n)]

        print(bfs(n, m, a))