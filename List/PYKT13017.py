def count_all(n):
    total = 1
    p = 2

    while p * p <= n:
        if n % p == 0:
            e = 0

            while n % p == 0:
                n //= p
                e += 1

            f = 1 if e % 2 == 0 else p * p

            for k in range(2 + e % 2, e + 1, 2):
                q = p ** k
                primitive = q * q

                if p != 2:
                    primitive -= (q // p) ** 2

                f = primitive + p ** 3 * f

            total *= f

        p += 1

    if n > 1:
        total *= n * n

    return total


def solve(n):
    freq = [0] * n

    for x in range(1, n):
        freq[x * x % n] += 1

    ordered = count_all(n) - 1 - 3 * freq[0]
    diagonal = 0

    for r, cnt in enumerate(freq):
        if cnt:
            ordered -= 2 * cnt * cnt
            ordered -= cnt * freq[-r]
            diagonal += cnt * freq[2 * r % n]

    return (ordered + diagonal) // 2


if __name__ == '__main__':
    n = int(input())
    print(solve(n))