import sys

def solve(n, k, a):
    m = 5 * k
    heSo = [0] + [1, -2, 3, -4, 5] * k    
    dp = [-10**18] * (m + 1)
    dp[0] = 0

    for i in range(n):
        for j in range(min(i + 1, m), 0, - 1):
            dp[j] = max(dp[j], dp[j - 1] + heSo[j] * a[i])
    
    return dp[m]

if __name__ == '__main__':
    data = iter(map(int, sys.stdin.buffer.read().split()))
    test = next(data)
    
    for _ in range(test):
        n, k = next(data), next(data)
        arr = [next(data) for _ in range(n)]
        
        # print(arr)
        print(solve(n, k, arr))