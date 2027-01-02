import sys


def extended_gcd(a: int, b: int):
    """Trả về (g, u, v) sao cho a * u + b * v = g = gcd(a, b)."""
    if b == 0:
        return a, 1, 0
    g, u1, v1 = extended_gcd(b, a % b)
    return g, v1, u1 - (a // b) * v1


def merge_congruences(r1: int, m1: int, r2: int, m2: int):
    """Gộp N ≡ r1 (mod m1) và N ≡ r2 (mod m2) thành N ≡ r (mod lcm)."""
    g, u, _ = extended_gcd(m1, m2)
    diff = r2 - r1
    if diff % g != 0:
        return None, None
    m2_g = m2 // g
    lcm = (m1 // g) * m2
    k = ((diff // g) * u) % m2_g
    r = (r1 + k * m1) % lcm
    return r, lcm


def solve_case(a: int, b: int, x: int, y: int, z: int, l: int, r: int) -> int:
    max_h = (min(a, b) - 1) // 2
    all_vols = [h * (a - 2 * h) * (b - 2 * h) for h in range(1, max_h + 1)]
    distinct_vols = sorted(set(all_vols), reverse=True)

    if len(distinct_vols) >= 3:
        v1, v2, v3 = distinct_vols[:3]
    else:
        v1, v2, v3 = sorted(all_vols, reverse=True)[:3]

    rem, mod = x % v1, v1
    rem, mod = merge_congruences(rem, mod, y % v2, v2)
    rem, mod = merge_congruences(rem, mod, z % v3, v3)

    # Số nguyên nhỏ nhất >= l thỏa mãn N ≡ rem (mod mod)
    return l + (rem - l) % mod


def main():
    data = sys.stdin.read().split()
    if not data:
        return

    t = int(data[0])
    out = []
    idx = 1
    for _ in range(t):
        a, b, x, y, z, l, r = map(int, data[idx : idx + 7])
        idx += 7
        out.append(str(solve_case(a, b, x, y, z, l, r)))

    sys.stdout.write("\n".join(out) + "\n")


if __name__ == "__main__":
    main()