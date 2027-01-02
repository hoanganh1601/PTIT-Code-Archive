import sys
from collections import deque

input = sys.stdin.readline

def bfs(u, graph, visited):
    q = deque([u])
    visited[u] = True

    while q:
        u = q.popleft()

        for v in graph[u]:
            if not visited[v]:
                visited[v] = True
                q.append(v)


def count(n, graph, remove):
    visited = [False] * (n + 1)
    visited[remove] = True

    cnt = 0

    for i in range(1, n + 1):
        if not visited[i]:
            bfs(i, graph, visited)
            cnt += 1

    return cnt


if __name__ == '__main__':
    test = int(input())

    for _ in range(test):
        n, m = map(int, input().split())
        graph = [[] for _ in range(n + 1)]

        for _ in range(m):
            u, v = map(int, input().split())
            graph[u].append(v)
            graph[v].append(u)

        ans = 0
        maxCnt = count(n, graph, 0)

        for i in range(1, n + 1):
            cnt = count(n, graph, i)

            if cnt > maxCnt:
                maxCnt = cnt
                ans = i

        print(ans)