import sys


def solve_case(k: int, c: list) -> int:
    total = sum(c)
    hi = total // k
    if hi == 0:
        return 0

    lo = 0
    while lo < hi:
        mid = (lo + hi + 1) // 2
        rows = 0
        rem = 0
        for x in c:
            s = rem + x
            if s >= mid:
                q = s // mid
                rows += q
                if rows >= k:
                    break
                rem = s - q * mid
            else:
                rem = x

        if rows >= k:
            lo = mid
        else:
            hi = mid - 1

    return lo * k


def main():
    data = sys.stdin.read().split()
    if not data:
        return

    t = int(data[0])
    idx = 1
    out = []
    for _ in range(t):
        n = int(data[idx])
        k = int(data[idx + 1])
        idx += 2
        c = list(map(int, data[idx : idx + n]))
        idx += n
        out.append(str(solve_case(k, c)))

    sys.stdout.write("\n".join(out) + "\n")


if __name__ == "__main__":
    main()