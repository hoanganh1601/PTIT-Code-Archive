import sys
input = sys.stdin.readline

if __name__ == '__main__':
    n, k = map(int, input().split())
    a = list(map(int, input().split()))
    b = list(map(int, input().split()))

    d = [a[i] - b[i] for i in range(n)]
    d.sort()

    ans = sum(b)

    for i in range(n):
        if i < k or d[i] < 0:
            ans += d[i]
        else:
            break

    print(ans)