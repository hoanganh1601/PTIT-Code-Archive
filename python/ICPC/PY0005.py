import math

MOD = 10**9 + 7 

if __name__ == '__main__':
    n, m = map(int, input().split())
    arr = list(map(int, input().split()))
    
    s = m - sum(arr)
    
    if s < 0:
        print(0)
    else:
        print(math.comb(s + n - 1, n - 1) % MOD)