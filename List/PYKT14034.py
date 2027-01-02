import sys

MOD = 1_000_000_007
W = 35
H_SHIFT = 34
H_VAL = 1 << H_SHIFT
LANE_MASK = (1 << W) - 1


def reduce_multi(x: int, one: int, h: int) -> int:
    if not x:
        return 0
    for k in (8, 4, 2, 1):
        km = k * MOD
        q = ((x + one * (H_VAL - km)) & h) >> H_SHIFT
        if q:
            x -= q * km
    return x


def reduce1(x: int, one: int, h: int) -> int:
    if not x:
        return 0
    q = ((x + one * (H_VAL - MOD)) & h) >> H_SHIFT
    if q:
        x -= q * MOD
    return x


def solve_up_to_19(b: str, limit_m: int) -> int:
    if limit_m <= 0:
        return 0

    n = len(b)
    idx = {}
    cur_l = 0
    one = 1
    h = H_VAL

    a = [0] * 6
    p = 1  
    total_a = 0

    for i in range(n + 1):
        if i > 0:
            slot = i % 6
            cur = reduce_multi(a[slot], one, h)
            a[slot] = 0

            if cur:
                total_a = reduce1(total_a + cur, one, h)

            if i == n:
                break

            if b[i - 1] == "1":
                p = cur + 1  
                p = reduce1(p + cur + 1, one, h)

        if b[i] == "1":
            v = 0
            end = i + 5 if i + 5 < n else n
            for j in range(i, end):
                v = (v << 1) | (1 if b[j] == "1" else 0)
                if v > limit_m:
                    break

                bit = idx.get(v)
                if bit is None:
                    bit = cur_l
                    idx[v] = bit
                    one |= one << (W << cur_l)
                    h = one << H_SHIFT
                    cur_l += 1

                block_bits = W << bit
                m = ((1 << block_bits) - 1) << block_bits
                step = block_bits << 1
                total_bits = W << cur_l
                while step < total_bits:
                    m |= m << step
                    step <<= 1

                p1 = p & m
                a[(j + 1) % 6] += p1 + ((p ^ p1) << block_bits)

    ans = 0
    target = 0
    for m_val in range(1, limit_m + 1):
        target |= 1 << idx[m_val]
        ans += (total_a >> (target * W)) & LANE_MASK
        if ans >= MOD:
            ans -= MOD
    return ans


def solve_exact_20(b: str) -> int:
    n = len(b)
    max_waste = n - 74
    full_20 = (1 << 20) - 1

    avail_suffix = [0] * (n + 1)
    for i in range(n - 1, -1, -1):
        mask = avail_suffix[i + 1]
        if b[i] == "1":
            v = 0
            end = i + 5 if i + 5 < n else n
            for j in range(i, end):
                v = (v << 1) | (1 if b[j] == "1" else 0)
                if v > 20:
                    break
                mask |= 1 << (v - 1)
        avail_suffix[i] = mask

    if avail_suffix[0] != full_20:
        return 0

    dp0 = [{} for _ in range(n + 1)]
    dp1 = [{} for _ in range(n + 1)]
    dp0[0][0] = 1
    if max_waste == 1:
        dp1[1][0] = 1

    def get_vals(pos: int):
        res = []
        v = 0
        end = pos + 5 if pos + 5 < n else n
        for j in range(pos, end):
            v = (v << 1) | (1 if b[j] == "1" else 0)
            if v > 20:
                break
            res.append((v, j + 1))
        return res

    for i in range(n):
        d0 = dp0[i]
        if i < 74:
            dp0[i] = None

        if d0:
            if b[i] == "1":
                for v, j in get_vals(i):
                    bit = 1 << (v - 1)
                    suf = avail_suffix[j]
                    nxt0 = dp0[j]
                    nxt1 = dp1[j]
                    for mask, cnt in d0.items():
                        if not (mask & bit):
                            nmask = mask | bit
                            if (nmask | suf) == full_20:
                                val = nxt0.get(nmask, 0) + cnt
                                nxt0[nmask] = val - MOD if val >= MOD else val
                        elif v == 1 and max_waste == 1:
                            if (mask | suf) == full_20:
                                val = nxt1.get(mask, 0) + cnt
                                nxt1[mask] = val - MOD if val >= MOD else val
            elif max_waste == 1 and i + 1 < n and b[i + 1] == "1":
                for v, j in get_vals(i + 1):
                    bit = 1 << (v - 1)
                    suf = avail_suffix[j]
                    nxt1 = dp1[j]
                    for mask, cnt in d0.items():
                        if not (mask & bit):
                            nmask = mask | bit
                            if (nmask | suf) == full_20:
                                val = nxt1.get(nmask, 0) + cnt
                                nxt1[nmask] = val - MOD if val >= MOD else val

        if max_waste == 1:
            d1 = dp1[i]
            dp1[i] = None
            if d1 and b[i] == "1":
                for v, j in get_vals(i):
                    bit = 1 << (v - 1)
                    suf = avail_suffix[j]
                    nxt1 = dp1[j]
                    for mask, cnt in d1.items():
                        if not (mask & bit):
                            nmask = mask | bit
                            if (nmask | suf) == full_20:
                                val = nxt1.get(nmask, 0) + cnt
                                nxt1[nmask] = val - MOD if val >= MOD else val

    if max_waste == 0:
        return dp0[74].get(full_20, 0)
    return (dp0[74].get(full_20, 0) + dp1[75].get(full_20, 0)) % MOD


def main():
    data = sys.stdin.read().split()
    if not data:
        return

    n = int(data[0])
    b = "".join(data[1:])[:n]

    present = [False] * 21
    for i in range(n):
        if b[i] == "1":
            v = 0
            end = i + 5 if i + 5 < n else n
            for j in range(i, end):
                v = (v << 1) | (1 if b[j] == "1" else 0)
                if v > 20:
                    break
                present[v] = True

    max_m = 0
    min_len = 0
    for m in range(1, 21):
        min_len += m.bit_length()
        if present[m] and min_len <= n:
            max_m = m
        else:
            break

    ans = solve_up_to_19(b, min(max_m, 19))
    if max_m == 20:
        ans = (ans + solve_exact_20(b)) % MOD

    sys.stdout.write(f"{ans}\n")


if __name__ == "__main__":
    main()