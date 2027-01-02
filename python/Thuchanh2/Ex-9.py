import sys
from math import gcd

def crt(r1, m1, r2, m2):
    g = gcd(m1, m2)
    if (r2 - r1) % g != 0:
        return None
    l = m1 // g * m2
    m2g = m2 // g
    t = ((r2 - r1) // g) * pow(m1 // g, -1, m2g) % m2g if m2g > 1 else 0
    return (r1 + m1 * t) % l, l

def main():
    data = sys.stdin.read().split()
    t = int(data[0])
    pos = 1
    out = []

    for _ in range(t):
        a, b, x, y, z, l, r = map(int, data[pos:pos + 7])
        pos += 7

        if a > b:
            a, b = b, a

        vols = []
        h = 1
        while a - 2 * h > 0:
            vols.append((a - 2 * h) * (b - 2 * h) * h)
            h += 1

        vols.sort(reverse=True)
        v1, v2, v3 = vols[0], vols[1], vols[2]

        if x >= v1 or y >= v2 or z >= v3:
            out.append(-1)
            continue

        res = crt(x, v1, y, v2)
        if res is None:
            out.append(-1)
            continue

        res = crt(res[0], res[1], z, v3)
        if res is None:
            out.append(-1)
            continue

        R, L = res
        n = l + ((R - l) % L)
        out.append(n if n <= r else -1)

    print("\n".join(map(str, out)))

main()