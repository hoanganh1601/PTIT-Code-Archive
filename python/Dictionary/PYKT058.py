import sys
from collections import deque

input = sys.stdin.readline

def bfs(u, v, block):
    vs = [False] * (n + 1)
    vs[block] = True
    vs[u] = True
    
    q = deque([u])
    while q:
        x = q.popleft()
        
        if x == v:
            return True
        
        for y in graph[x]:
            if not vs[y]:
                vs[y] = True
                q.append(y)
    
    return False

if __name__ == "__main__":
    test = int(input().strip())
    for _ in range(test):
        n, m, u, v = map(int, input().strip().split())
        
        graph = [[] for _ in range(n + 1)]
        
        for _ in range(m):
            a, b = map(int, input().strip().split())
            graph[a].append(b)
        
        ans = 0
        
        for i in range(1, n + 1):
            if i == u or i == v:
                continue
            
            # block i  - kiem tra co ton tai duong di khong
            if not bfs(u, v, i):
                ans += 1
        
        print(ans)


