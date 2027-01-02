import sys


def solve(n, mod, s):
    m = len(s)

    if n < m or mod == 1:
        return 0

    if n == m:
        return 1

    # Xây dựng hệ số truy hồi
    coef = [0] * (m + 1)
    coef[1] = 26
    coef[m] -= 1

    for d in range(1, m):
        if s[d:] == s[:-d]:
            coef[d] -= 1
            coef[d + 1] += 26

    terms = [(j, coef[j]) for j in range(1, m + 1)
             if coef[j]]

    # Lũy thừa đa thức
    p = [1] + [0] * (m - 1)

    for bit in bin(n)[2:]:
        q = [0] * (2 * m - 1)

        for i, a in enumerate(p):
            if a:
                for j, b in enumerate(p):
                    q[i + j] += a * b

        if bit == '1':
            q.insert(0, 0)

        # Hạ bậc đa thức
        for i in range(len(q) - 1, m - 1, -1):
            v = q[i] % mod

            if v:
                for j, c in terms:
                    q[i - j] += v * c

        p = [v % mod for v in q[:m]]

    avoid = 0

    for v in reversed(p):
        avoid = (avoid * 26 + v) % mod

    return (pow(26, n, mod) - avoid) % mod


if __name__ == '__main__':
    input = sys.stdin.buffer.readline

    for _ in range(int(input())):
        n, mod = map(int, input().split())
        s = input().strip()

        print(solve(n, mod, s))