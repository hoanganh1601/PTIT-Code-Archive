if __name__ == '__main__':
    n = int(input())
    deg = [0] * (n + 1)
    
    for i in range(n - 1):
        u, v = map(int, input().split())
        deg[u] += 1
        deg[v] += 1
    
    if n == 1:
        print("Yes")
    else:
        cnt = 0
        for i in range(1, n + 1):
            if deg[i] == n - 1:
                cnt += 1
            elif deg[i] != 1:
                cnt -= 1
                break
        
        if cnt == 1:
            print("Yes")
        else:
            print("No")