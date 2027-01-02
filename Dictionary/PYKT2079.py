import sys

cnt = [0] * 1000
pref = [0] * 1001
tail = [0] * 1000

for x in range(1000):
    cnt[x] = cnt[x // 10] + (x % 10 in (6, 8))

    pref[x + 1] = pref[x] + cnt[x]

    if x > 0:
        tail[x] = tail[x - 1]

    if x % 8 == 0:
        tail[x] += cnt[x]


def solve(n):
    q, r = divmod(n, 1000)

    ans = q * tail[999] + tail[r]

    block = 125
    ways = r // 8 + 1

    while q:
        q, d = divmod(q, 1000)

        ans += (q * pref[1000] + pref[d]) * block
        ans += cnt[d] * ways

        ways += d * block
        block *= 1000

    return ans


if __name__ == '__main__':
    data = iter(map(int, sys.stdin.buffer.read().split()))
    test = next(data)

    ans = []

    for _ in range(test):
        n = next(data)
        ans.append(str(solve(n)))

    sys.stdout.write('\n'.join(ans))