import sys
input = sys.stdin.readline

MOD = 10**9 + 7

def solve(n, k):
    ans = 0
    mu = 1

    while k > 0:
        if k % 2 == 1:
            ans = (ans + mu) % MOD

        mu = (mu * n) % MOD
        k //= 2

    return ans

if __name__ == '__main__':
    test = int(input())

    for _ in range(test):
        n, k = map(int, input().split())
        print(solve(n, k))