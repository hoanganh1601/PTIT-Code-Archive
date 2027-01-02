import sys
import math


def discrete_log(a: int, b: int, m: int) -> int:
    a %= m
    b %= m

    if b == 1:
        return 0
    if b == 0:
        return -1

    n = math.isqrt(m) + 1

    # Baby steps: tính a^j mod m với 0 <= j < n
    baby_steps = {}
    cur = 1
    for j in range(n):
        if cur == b:
            return j
        if j > 0 and cur == 1:
            return -1  # Đã lặp hết chu kỳ nhưng không gặp b
        baby_steps[cur] = j
        cur = (cur * a) % m

    # Sau vòng lặp trên, cur đang bằng (a^n) % m
    # Tính nghịch đảo modulo: factor = (a^n)^(-1) mod m
    factor = pow(cur, -1, m)

    # Giant steps: tính b * (a^-n)^i mod m với 1 <= i < n
    cur = b
    for i in range(1, n):
        cur = (cur * factor) % m
        if cur in baby_steps:
            return i * n + baby_steps[cur]

    return -1


def main():
    data = sys.stdin.read().split()
    if not data:
        return

    t = int(data[0])
    out = []
    idx = 1
    for _ in range(t):
        a = int(data[idx])
        b = int(data[idx + 1])
        m = int(data[idx + 2])
        idx += 3
        out.append(str(discrete_log(a, b, m)))

    sys.stdout.write("\n".join(out) + "\n")


if __name__ == "__main__":
    main()