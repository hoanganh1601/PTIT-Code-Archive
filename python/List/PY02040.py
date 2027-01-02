import math

if __name__ == '__main__':
    n = int(input())
    arr = [list(map(int, input().split())) for _ in range(n)]
    k = int(input())
    
    up, down = 0, 0
    
    for i in range(n):
        for j in range(n):
            if j < n - i - 1:
                up += arr[i][j]
            elif j > n - i - 1:
                down += arr[i][j]
    
    check = int(math.fabs(up - down))
    
    if check <= k:
        print("YES")
    else:
        print("NO")
    
    print(check)