import sys


def add(A, B):
    return [[(x + y) % 10 for x, y in zip(a, b)]
            for a, b in zip(A, B)]


def mul(A, B):
    cols = list(zip(*B))

    return [[sum(x * y for x, y in zip(row, col)) % 10
             for col in cols] for row in A]


def solve(A, k):
    if k == 1:
        return A, A

    P, S = solve(A, k // 2)

    S = add(S, mul(P, S))
    P = mul(P, P)

    if k % 2 == 1:
        P = mul(P, A)
        S = add(S, P)

    return P, S


if __name__ == '__main__':
    data = iter(map(int, sys.stdin.buffer.read().split()))

    n, k = next(data), next(data)

    A = [[next(data) % 10 for _ in range(n)]
         for _ in range(n)]

    _, B = solve(A, k)

    for row in B:
        print(*row)