import sys
from collections import deque

input = sys.stdin.readline

def topo(graph, indegree):
    q = deque()
    for u in indegree:
        if indegree[u] == 0:
            q.append(u)
    
    cnt = 0
    
    while q:
        u = q.popleft()
        cnt += 1
        for v in graph.get(u, []):
            indegree[v] -= 1
            if indegree[v] == 0:
                q.append(v)
        
    
    return cnt == len(indegree)

if __name__ == '__main__':
    n = int(input())
    
    graph = {}
    indegree = {}
    
    for _ in range(n):
        a, op, b = input().split()
        if op == '>':
            a, b = b, a
        
        if a not in graph:
            graph[a] = []
        
        graph[a].append(b)
        
        indegree[a] = indegree.get(a, 0)
        indegree[b] = indegree.get(b, 0) + 1
        
    if topo(graph, indegree):
        print("possible")
    
    else:
        print("impossible")