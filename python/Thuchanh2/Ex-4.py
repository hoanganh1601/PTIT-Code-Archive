from collections import deque

if __name__ == '__main__':
    n, m, x = map(int, input().split())
    adj = {i: [] for i in range(1, n + 1)}
    
    for _ in range(m):
        u, v = map(int, input().split())
        adj[u].append(v)
        adj[v].append(u)
    vs = [False] * (n + 1)
    q = deque([x])
    vs[x] = True

    while q:
        u = q.popleft()
        for v in adj[u]:
            if not vs[v]:
                vs[v] = True
                q.append(v)
    
    kt_lien_thong = False
    for i in range(1, n + 1):
        if not vs[i]:
            print(i)
            kt_lien_thong = True
    
    if not kt_lien_thong:
        print(0)
