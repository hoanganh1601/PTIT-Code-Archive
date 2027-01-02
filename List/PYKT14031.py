import sys


def main():
    data = sys.stdin.read().split()
    if not data:
        return

    n = int(data[0])
    m = int(data[1])
    k = int(data[2])
    teams = "".join(data[3:])

    t_mask = 0
    for i, ch in enumerate(teams):
        if ch == "1":
            t_mask |= 1 << i

    all_ones = (1 << n) - 1
    t_inv = all_ones ^ t_mask
    shift = n - 1

    in_vals = []
    in_or = 0
    in_and = all_ones
    out_or = []
    out_and = []

    wc = 0
    for c in range(m - 1, -1, -1):
        if out_or:
            cur_or = in_or | out_or[-1]
            cur_and = in_and & out_and[-1]
        else:
            cur_or = in_or
            cur_and = in_and

        if len(in_vals) + len(out_or) == k and (cur_or == 0 or cur_and == all_ones):
            wc = cur_or
            break

        r_or = (cur_or >> 1) | ((cur_or & 1) << shift)
        r_and = (cur_and >> 1) | ((cur_and & 1) << shift)
        wc = (t_mask & r_or) | (t_inv & r_and)

        if c == 0:
            break

        in_vals.append(wc)
        in_or |= wc
        in_and &= wc

        if len(in_vals) + len(out_or) > k:
            if not out_or:
                o = 0
                a = all_ones
                while in_vals:
                    v = in_vals.pop()
                    o |= v
                    a &= v
                    out_or.append(o)
                    out_and.append(a)
                in_or = 0
                in_and = all_ones
            out_or.pop()
            out_and.pop()

    res = format(wc, f"0{n}b")[::-1]
    sys.stdout.write(" ".join(res) + "\n")


if __name__ == "__main__":
    main()