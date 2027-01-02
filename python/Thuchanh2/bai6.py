import sys
from itertools import permutations
from collections import defaultdict

def solve(a):
    total = sum(a)
    if total % 3:
        return 0
    S = total // 3
    pairs = defaultdict(list)                 # tổng -> các cặp (x, y, mask)
    for x in range(12):
        for y in range(12):
            if x != y:
                pairs[a[x] + a[y]].append((x, y, (1 << x) | (1 << y)))
    cnt = 0
    for t0, t2, t4 in permutations(range(12), 3):
        if t0 > t2 or t0 > t4:
            continue
        used = (1 << t0) | (1 << t2) | (1 << t4)
        P1 = [p for p in pairs.get(S - a[t0] - a[t2], ()) if not p[2] & used]
        P3 = [p for p in pairs.get(S - a[t2] - a[t4], ()) if not p[2] & used]
        P5 = [p for p in pairs.get(S - a[t4] - a[t0], ()) if not p[2] & used]
        for v1, v2, m1 in P1:
            u1 = used | m1
            for v3, v4, m3 in P3:
                if m3 & u1:
                    continue
                u2 = u1 | m3
                for v5, v0, m5 in P5:
                    if m5 & u2:
                        continue
                    u3 = u2 | m5
                    rem = [i for i in range(12) if not (u3 >> i) & 1]
                    for t1, t3, t5 in permutations(rem):
                        if (a[t5] + a[v0] + a[v1] + a[t1] == S and
                            a[t1] + a[v2] + a[v3] + a[t3] == S and
                            a[t3] + a[v4] + a[v5] + a[t5] == S):
                            cnt += 1
    return cnt // 4

def main():
    data = sys.stdin.read().split()
    T = int(data[0])
    out = []
    for k in range(T):
        a = list(map(int, data[1 + 12*k : 13 + 12*k]))
        out.append(str(solve(a)))
    print("\n".join(out))

main()