m, n = map(int, input().split())
arr = [list(map(int, input().split())) for _ in range(m)]

visited = [[False] * n for _ in range (m)]

ans = 0

for i in range(m):
    for j in range(n):
        if arr[i][j] == -1:
            for x in range(i - 1, i + 2):
                for y in range(j - 1, j + 2):
                    
                    if x == i and y == j:
                        continue
                    
                    if 0 <= x < m and 0 <= y < n and not visited[x][y]:
                        ans += arr[x][y]
                        visited[x][y] = True

print(ans)