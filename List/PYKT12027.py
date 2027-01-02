import sys

def solve(a):
    n = len(a)
    size = 512
    m = (n + size - 1) // size

    used = bytearray(n)
    bit = [0] * (m + 1)

    query = [[] for _ in range(m)]
    update = [[] for _ in range(m)]

    for b in range(m):
        i = b
        while i:
            query[b].append(i)
            i &= i - 1

        i = b + 1
        while i <= m:
            update[b].append(i)
            i += i & -i

    ans = 0

    for pos in reversed(sorted(range(n), key=a.__getitem__)):
        b = pos // size

        ans += used.count(1, b * size, pos)
        used[pos] = 1

        for i in query[b]:
            ans += bit[i]

        for i in update[b]:
            bit[i] += 1

    return ans

if __name__ == '__main__':
    data = iter(map(int, sys.stdin.buffer.read().split()))

    n = next(data)
    a = list(data)

    print(solve(a))