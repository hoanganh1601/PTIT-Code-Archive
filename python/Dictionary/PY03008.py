import sys

def check(a):
    for u, val in a.items():
        if val == n - 1:
            return True
    
    return False

if __name__ == '__main__':
    data = iter(map(int, sys.stdin.buffer.read().split()))
    n = next(data)
    
    degree = {}
    
    for _ in range(n - 1):
        u, v = next(data), next(data)
        degree[u] = degree.get(u, 0) + 1
        degree[v] = degree.get(v, 0) + 1
    
    if check(degree):
        print("Yes")
    else:
        print("No")
        