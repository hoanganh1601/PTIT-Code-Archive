import sys
from itertools import islice
from operator import add


def iter_ints():
    rem = b""
    while True:
        chunk = sys.stdin.buffer.read(65536)
        if not chunk:
            if rem:
                yield int(rem)
            break
        data = rem + chunk
        parts = data.split()
        if not parts:
            rem = b""
            continue
        if chunk[-1] > 32:  
            rem = parts.pop()
        else:
            rem = b""
        for tok in parts:
            yield int(tok)


def main():
    it = iter_ints()
    try:
        n = next(it)
        k = next(it)
    except StopIteration:
        return

    cnt = [0] * (k + 1)
    for x in islice(it, n):
        cnt[x] += 1

    c = [x for x in cnt if x > 0]
    c.sort()
    m = len(c)
    c_rev = c[::-1]
    c_max = c[-1]

    ans = m * c_max

    for p in range(m // 2, 0, -1):
        r = m - p
        limit = (ans - 1) // r

        if c_max > limit:
            break

        if c[0] + c[2 * p - 1] > limit or c[p - 1] + c[p] > limit:
            continue

        max_pair = max(map(add, c[:p], c_rev[m - 2 * p : m - p]))
        s = c_max if c_max > max_pair else max_pair
        cost = r * s
        if cost < ans:
            ans = cost

    sys.stdout.write(f"{ans}\n")


if __name__ == "__main__":
    main()