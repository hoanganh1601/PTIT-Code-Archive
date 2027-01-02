if __name__ == '__main__':
    n = int(input())
    if n == 1:
        print("Yes")
    else:
        deg = [0] * (n + 1)
        for _ in range(n - 1):
            u, v = map(int, input().split())
            deg[u] += 1
            deg[v] += 1
        
        if (n - 1) in deg:
            print("Yes")
        else:
            print("No")