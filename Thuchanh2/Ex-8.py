# ORDER = [1, 2, 3, 4, 0, 5, 7, 6, 10, 8, 9, 11]
# R = [4, 0, 3, 6, 10, 2, 9, 1, 5, 8, 11, 7]
# F = [0, 4, 3, 2, 1, 6, 5, 10, 9, 8, 7, 11]

# def is_smallest(v):
#     current = list(v)
#     for _ in range(6):
#         if current < v: 
#             return False
        
#         flip = [current[F[j]] for j in range(12)]
#         if flip < v: 
#             return False
        
#         current = [current[R[j]] for j in range(12)]
#     return True

# if __name__ == '__main__':
#     test = int(input())
#     for _ in range(test):
#         arr = list(map(int, input().split()))
#         total_sum = sum(arr)
        
#         if total_sum % 3 != 0:
#             print(0)
#             continue
            
#         target = total_sum // 3
#         used = [False] * 12
#         val = [0] * 12
#         ans = [0]
        
#         def dfs(step):
#             if step == 4 and sum(val[1:5]) != target: 
#                 return
#             if step == 7 and val[0]+val[2]+val[5]+val[7] != target: 
#                 return
#             if step == 9 and val[0]+val[3]+val[6]+val[10] != target: 
#                 return
#             if step == 11 and sum(val[7:11]) != target: 
#                 return
#             if step == 12:
#                 if val[1] + val[5] + val[8] + val[11] != target: 
#                     return
#                 if val[4] + val[6] + val[9] + val[11] != target: 
#                     return
#                 if is_smallest(val):
#                     ans[0] += 1
#                 return
                
#             for i in range(12):
#                 if not used[i]:
#                     if i > 0 and arr[i] == arr[i-1] and not used[i-1]: 
#                         continue
#                     used[i] = True
#                     val[ORDER[step]] = arr[i]
#                     dfs(step + 1)
#                     used[i] = False
                    
#         dfs(0)
#         print(ans[0])
        
#         import sys
# from math import gcd

# def crt(r1, m1, r2, m2):
#     g = gcd(m1, m2)
#     if (r2 - r1) % g != 0:
#         return None
#     l = m1 // g * m2
#     m2g = m2 // g
#     t = ((r2 - r1) // g) * pow(m1 // g, -1, m2g) % m2g if m2g > 1 else 0
#     return (r1 + m1 * t) % l, l

# def main():
#     data = sys.stdin.read().split()
#     t = int(data[0])
#     pos = 1
#     out = []

#     for _ in range(t):
#         a, b, x, y, z, l, r = map(int, data[pos:pos + 7])
#         pos += 7

#         if a > b:
#             a, b = b, a

#         vols = []
#         h = 1
#         while a - 2 * h > 0:
#             vols.append((a - 2 * h) * (b - 2 * h) * h)
#             h += 1

#         vols.sort(reverse=True)
#         v1, v2, v3 = vols[0], vols[1], vols[2]

#         if x >= v1 or y >= v2 or z >= v3:
#             out.append(-1)
#             continue

#         res = crt(x, v1, y, v2)
#         if res is None:
#             out.append(-1)
#             continue

#         res = crt(res[0], res[1], z, v3)
#         if res is None:
#             out.append(-1)
#             continue

#         R, L = res
#         n = l + ((R - l) % L)
#         out.append(n if n <= r else -1)

#     print("\n".join(map(str, out)))

# main()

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