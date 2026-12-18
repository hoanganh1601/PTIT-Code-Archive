import sys
from collections import deque

def bfs(target):
    q = deque([target])
    vs[target] = True
    while q:
        x = q.popleft()
        for y in graph[x]:
            if not vs[y]:
                vs[y] = True
                q.append(y)

if __name__ == '__main__':
    data = iter(map(int, sys.stdin.buffer.read().split()))
    
    n, m, x = next(data), next(data), next(data)
    graph = [[] for _ in range(n + 1)]
    for _ in range(m):
        u, v = next(data), next(data)
        graph[u].append(v)
        graph[v].append(u)
    
    vs = [False] * (n + 1)
    bfs(x)
    
    ans = []
    
    for i in range(1, n + 1):
        if not vs[i]:
            ans.append(i)
    
    if ans:
        print(*ans, sep = "\n")
    else:
        print(0)
        