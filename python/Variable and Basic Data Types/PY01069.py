from collections import deque

n = int(input())
q = deque(['2', '3', '5', '7'])

while q:
    s = q.popleft()
    if len(set(s)) == 4 and s[-1] != '2':
        print(s)
    
    if len(s) < n:
        for i in '2357':
            q.append(s + i)
    