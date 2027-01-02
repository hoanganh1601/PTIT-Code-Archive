import sys
input = sys.stdin.readline

def cross(a, b, c):
    return (b[0] - a[0]) * (c[1] - a[1]) - \
           (b[1] - a[1]) * (c[0] - a[0])

def convexHull(arr):
    arr = sorted(set(arr))

    lower = []
    for p in arr:
        while len(lower) >= 2 and cross(lower[-2], lower[-1], p) <= 0:
            lower.pop()
        lower.append(p)

    upper = []
    for p in reversed(arr):
        while len(upper) >= 2 and cross(upper[-2], upper[-1], p) <= 0:
            upper.pop()
        upper.append(p)

    return lower[:-1] + upper[:-1]

def area(arr):
    n = len(arr)
    ans = 0

    for i in range(n):
        j = (i + 1) % n
        ans += arr[i][0] * arr[j][1] - arr[i][1] * arr[j][0]

    return abs(ans) / 2

if __name__ == '__main__':
    test = int(input())

    for _ in range(test):
        n = int(input())
        arr = [tuple(map(int, input().split())) for _ in range(n)]

        hull = convexHull(arr)

        print(f"{area(hull):.3f}")