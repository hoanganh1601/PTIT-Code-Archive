n = int(input())
a = [list(map(int, input().split())) for _ in range(n)]

b = [0] * n

if n == 2:
    b[0] = a[0][1] // 2
    
else:
    b[0] = a[0][1] + a[0][2] - a[1][2]
    b[0] //= 2

for i in range(1, n):
    b[i] = a[0][i] - b[0] 

print(*b)