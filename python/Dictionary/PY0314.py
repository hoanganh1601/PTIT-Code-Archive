import sys
input = sys.stdin.buffer.readline

def solve(n, k, a):
    if n == k:
        return min(a)

    while True:
        t = sum(a) // k

        if t == 0 or k == 1:
            return t

        a = [x for x in a if x <= t]
        m = len(a)

        if m == n:
            return t

        k -= n - m
        n = m

if __name__ == '__main__':
    test = int(input())

    for _ in range(test):
        n, k = map(int, input().split())
        a = list(map(int, input().split()))

        print(solve(n, k, a))