import sys
from math import prod
input = sys.stdin.readline

def solve(n, u, a):
    a.sort()
    a.append(1.0)

    for i in range(1, n + 1):
        need = (a[i] - a[i - 1]) * i

        if u >= need:
            u -= need

            for j in range(i):
                a[j] = a[i]
        else:
            for j in range(i):
                a[j] += u / i
            break

    return prod(a[:n])

if __name__ == '__main__':
    test = int(input())

    for _ in range(test):
        n = int(input())
        u = float(input())
        a = list(map(float, input().split()))

        print(f"{solve(n, u, a):.6f}")