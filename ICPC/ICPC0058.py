import sys
from collections import deque

def bfs(u, v, block):
    vs = [False] * (n  + 1)
    vs[u] = True
    
    q = deque([u])
    while q:
        x = q.popleft()
        
        if x == v:
            return True
        
        for y in graph[x]:
            if y == block:
                continue
            if not vs[y]:
                vs[y] = True
                q.append(y)
                
    return False
            

if __name__ == '__main__':
    data = iter(map(int, sys.stdin.buffer.read().split()))
    test = next(data)
    
    for _ in range(test):
        n, m, u, v = next(data), next(data), next(data), next(data)
        graph = [[] for _ in range(n + 1)]

        for _ in range(m):
            x, y = next(data), next(data)
            graph[x].append(y)
        
        cnt = 0
        
        for i in range(1, n + 1):
            if i == u or i == v:
                continue
        
            if not bfs(u, v, i):
                cnt += 1    

        print(cnt)
    