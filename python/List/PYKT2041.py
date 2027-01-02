import sys


def p1(n: int) -> int:
    return n * (n + 1) // 2


def p2(n: int) -> int:
    return n * (n + 1) * (2 * n + 1) // 6


def p3(n: int) -> int:
    s = n * (n + 1) // 2
    return s * s


def calc_quad(x: int, y: int) -> int:
    """Tính G(x, y) trong O(1) bằng công thức tổng lũy thừa."""
    res = 0
    v = y + 1

    # Phần 1: 1 <= m <= min(y, x // 2)
    m1 = y if y < (x // 2) else (x // 2)
    if m1 > 0:
        s1 = p1(m1)
        s2 = p2(m1)
        s3 = p3(m1)
        res += (
            3 * s3
            - (3 * v + 2 * x + 3) * s2
            + (v * (2 * x + 3) + x + 1) * s1
            - v * (x + 1) * m1
        )

    # Phần 2: m1 < m <= min(y, x - 1), đặt t = x - m
    m2 = y if y < (x - 1) else (x - 1)
    if m2 > m1:
        lt = x - m2
        rt = x - m1 - 1
        d = v - x
        s1 = p1(rt) - p1(lt - 1)
        s2 = p2(rt) - p2(lt - 1)
        s3 = p3(rt) - p3(lt - 1)
        res += s3 + (d + 1) * s2 + d * s1

    return res


def solve_case(x: int, y: int) -> int:
    if x <= 0 or y <= 0:
        return 0

    k = x if x < y else y
    u = x + 1
    v = y + 1
    axes = 4 * (k * u * v - (u + v) * p1(k) + p2(k))
    return axes + 2 * calc_quad(x, y) + 2 * calc_quad(y, x)


def main():
    data = sys.stdin.read().split()
    if not data:
        return

    t = int(data[0])
    out = []
    idx = 1
    for _ in range(t):
        x = int(data[idx])
        y = int(data[idx + 1])
        idx += 2
        out.append(str(solve_case(x, y)))

    sys.stdout.write("\n".join(out) + "\n")


if __name__ == "__main__":
    main()