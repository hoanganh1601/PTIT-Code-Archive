import sys
input = sys.stdin.buffer.readline

def solve(n, a):
    right = [10**9 + 1] * (n + 1)

    for i in range(n - 1, -1, -1):
        right[i] = min(a[i], right[i + 1])

    left = -1
    ans = 0

    for i in range(n):
        if left <= a[i] < right[i + 1]:
            ans += 1

        if a[i] > left:
            left = a[i]

    return ans

if __name__ == '__main__':
    test = int(input())

    for _ in range(test):
        n = int(input())
        a = list(map(int, input().split()))

        print(solve(n, a))