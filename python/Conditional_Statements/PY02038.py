import sys
input = sys.stdin.readline

if __name__ == '__main__':
    n = int(input())
    arr = [input().strip() for _ in range(n)]
    
    res = 0
    for i in range(n):
        row, col = 0, 0
        for j in range(n):
            if arr[i][j] == 'C':
                row += 1
            if arr[j][i] == 'C':
                col += 1
        
        res += row * (row - 1) // 2
        res += col * (col - 1) // 2
    
    print(res)