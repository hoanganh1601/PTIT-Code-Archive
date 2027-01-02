import sys
from collections import deque

def bfs(u):
    q = deque([u])
    vs[u] = True
    
    vertex, edge = 0, 0
    
    while q:
        x = q.popleft()
        
        vertex += 1
        edge += len(graph[x])
        
        for y in graph[x]:
            if not vs[y]:
                vs[y] = True
                q.append(y)

    edge //= 2
    
    return edge == vertex * (vertex - 1) // 2
    
if __name__ == '__main__':
    data = iter(map(int, sys.stdin.buffer.read().split()))
    n = next(data)
    m = next(data)
    
    graph = [[] for _ in range(n + 1)]
    for _ in range(m):
        u, v = next(data), next(data)
        graph[u].append(v)
        graph[v].append(u)
    
    cnt = 0
    vs = [False] * (n + 1)
    check = True
    for i in range(1, n + 1):
        if not vs[i]:
            cnt += 1
            
            if cnt > 2 or not bfs(i):
                check = False
                break
    
    if check:
        print("YES")
    else:
        print("NO")
                