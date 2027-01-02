import sys
from array import array

def solve(a):
    groups = [array('I') for _ in range(4096)]
    prev = []

    for x in a:
        cur = [x]
        last = x

        for y in prev:
            v = x | y

            if v != last:
                cur.append(v)
                last = v

        for v in cur:
            groups[v >> 18].append(v)

        prev = cur

    return sum(len(set(g)) for g in groups)

if __name__ == '__main__':
    n = int(sys.stdin.buffer.readline())
    a = map(int, sys.stdin.buffer.read().split())

    print(solve(a))