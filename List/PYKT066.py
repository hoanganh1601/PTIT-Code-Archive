import sys
from math import gcd

def solve(n, k, a):
    ans = n + 1
    
    for i in range(n):
        g = 0
        for j in range(i, n):
            g = gcd(g, a[j])
            if g == k:
                ans = min(ans, j - i + 1)
                break
            
            if g % k != 0:
                break
        
        if ans == 1:
            return 1
    
    if ans == n + 1:
        return -1
    return ans

if __name__ == '__main__':
    data = iter(map(int, sys.stdin.buffer.read().split()))
    test = next(data)
    
    for _ in range(test):
        n, k = next(data), next(data)
        arr = [next(data) for _ in range(n)]
        
        print(solve(n, k, arr))