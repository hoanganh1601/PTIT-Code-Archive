import sys
from fractions import Fraction


def solve(a, n):
    for i in range(n):
        pivot = i

        while pivot < n and a[pivot][i] == 0:
            pivot += 1

        if pivot == n:
            return None

        a[i], a[pivot] = a[pivot], a[i]

        for j in range(i + 1, n):
            if a[j][i] == 0:
                continue

            factor = a[j][i] / a[i][i]

            for k in range(i, n + 1):
                a[j][k] -= factor * a[i][k]

    # Thế ngược tìm nghiệm
    x = [0] * n

    for i in range(n - 1, -1, -1):
        s = a[i][n]

        for j in range(i + 1, n):
            s -= a[i][j] * x[j]

        x[i] = s / a[i][i]

    return x


def format_value(x):
    v = round(x * 1000)
    sign = '-' if v < 0 else ''

    whole, part = divmod(abs(v), 1000)

    return f'{sign}{whole}.{part:03d}'


if __name__ == '__main__':
    data = iter(sys.stdin.read().split())
    test = int(next(data))

    for _ in range(test):
        n = int(next(data))

        a = [[Fraction(next(data)) for _ in range(n)]
             for _ in range(n)]

        for row in a:
            row.append(Fraction(next(data)))

        ans = solve(a, n)

        if ans is None:
            print(-1)
        else:
            print(' '.join(map(format_value, ans)))