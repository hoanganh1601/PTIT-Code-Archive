import sys
from math import isqrt


def sang_uoc(m):
    cnt = [0] * (m + 1)

    for i in range(1, isqrt(m) + 1):
        cnt[i * i] += 1

        for j in range(i * i + i, m + 1, i):
            cnt[j] += 2

    return cnt


if __name__ == '__main__':
    data = map(int, sys.stdin.buffer.read().split())
    t = next(data)
    a = list(data)

    cnt = sang_uoc(max(a, default=0))

    sys.stdout.write('\n'.join(str(cnt[n]) for n in a))