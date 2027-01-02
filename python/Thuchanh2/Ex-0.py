# Ex-1
class ThiSinh:
    def __init__(self, ma_idx, ho_ten, diem_thi, dan_toc, khu_vuc):
        self.ma_ts = f"TS{ma_idx:02d}"
        self.ho_ten = " ".join([w.capitalize() for w in ho_ten.strip().split()])
        
        diem_kv = 1.5 if khu_vuc == 1 else (1.0 if khu_vuc == 2 else 0.0)
        diem_dt = 0.0 if dan_toc.strip() == "Kinh" else 1.5
        
        self.tong_diem = diem_thi + diem_kv + diem_dt
        self.trang_thai = "Do" if self.tong_diem >= 20.5 else "Truot"

try:
    n = int(input())
    ds = []
    for i in range(1, n + 1):
        ten = input()
        diem = float(input())
        dan_toc = input()
        khu_vuc = int(input())
        ds.append(ThiSinh(i, ten, diem, dan_toc, khu_vuc))
        
    ds.sort(key=lambda x: (-x.tong_diem, x.ma_ts))
    for ts in ds:
        print(f"{ts.ma_ts} {ts.ho_ten} {ts.tong_diem:.1f} {ts.trang_thai}")
except EOFError:
    pass

# Ex-3
import sys
sys.setrecursionlimit(200000)

def find_root(parent, u):
    if parent[u] == u: return u
    parent[u] = find_root(parent, parent[u])
    return parent[u]

try:
    q = int(input())
    parent = [i for i in range(100005)]
    
    for _ in range(q):
        x, y, z = map(int, input().split())
        if z == 1:
            root_x = find_root(parent, x)
            root_y = find_root(parent, y)
            if root_x != root_y:
                parent[root_x] = root_y
        else:
            print(1 if find_root(parent, x) == find_root(parent, y) else 0)
except EOFError:
    pass

# Ex-4
from collections import deque

try:
    n, m, x = map(int, input().split())
    adj = {i: [] for i in range(1, n + 1)}
    
    for _ in range(m):
        u, v = map(int, input().split())
        adj[u].append(v)
        adj[v].append(u)
        
    visited = [False] * (n + 1)
    q = deque([x])
    visited[x] = True
    
    while q:
        u = q.popleft()
        for v in adj[u]:
            if not visited[v]:
                visited[v] = True
                q.append(v)
                
    has_disconnected = False
    for i in range(1, n + 1):
        if not visited[i]:
            print(i)
            has_disconnected = True
            
    if not has_disconnected:
        print(0)
except EOFError:
    pass

#Ex-5
try:
    n = int(input())
    if n == 1:
        print("Yes")
    else:
        degree = [0] * (n + 1)
        for _ in range(n - 1):
            u, v = map(int, input().split())
            degree[u] += 1
            degree[v] += 1
            
        print("Yes" if (n - 1) in degree else "No")
except EOFError:
    pass

#Ex-6
try:
    n = int(input())
    a = list(map(int, input().split()))
    
    min_steps = -1
    chosen_value = -1
    
    for target in a:
        current_steps = sum(abs(x - target) for x in a)
        if min_steps == -1 or current_steps < min_steps:
            min_steps = current_steps
            chosen_value = target
            
    print(f"{min_steps} {chosen_value}")
except EOFError:
    pass

# Ex-7
def get_rotation_sum(s):
    return sum(ord(c) - ord('A') for c in s) % 26

def rotate_string(s, k):
    return "".join(chr((ord(c) - ord('A') + k) % 26 + ord('A')) for c in s)

try:
    t = int(input())
    for _ in range(t):
        s = input().strip()
        half_len = len(s) // 2
        s1, s2 = s[:half_len], s[half_len:]
        
        s1 = rotate_string(s1, get_rotation_sum(s1))
        s2 = rotate_string(s2, get_rotation_sum(s2))
        
        result = "".join(
            chr((ord(s1[i]) - ord('A') + ord(s2[i]) - ord('A')) % 26 + ord('A')) 
            for i in range(half_len)
        )
        print(result)
except EOFError:
    pass

#Ex-8
ORDER = [1, 2, 3, 4, 0, 5, 7, 6, 10, 8, 9, 11]
R = [4, 0, 3, 6, 10, 2, 9, 1, 5, 8, 11, 7]
F = [0, 4, 3, 2, 1, 6, 5, 10, 9, 8, 7, 11]

def is_smallest(V):
    current = list(V)
    for _ in range(6):
        if current < V: return False
        
        flipped = [current[F[j]] for j in range(12)]
        if flipped < V: return False
        
        current = [current[R[j]] for j in range(12)]
    return True

try:
    t = int(input())
    for _ in range(t):
        a = list(map(int, input().split()))
        total_sum = sum(a)
        
        if total_sum % 3 != 0:
            print(0)
            continue
            
        target = total_sum // 3
        a.sort()
        used = [False] * 12
        val = [0] * 12
        ans = [0]
        
        def dfs(step):
            if step == 4 and sum(val[1:5]) != target: return
            if step == 7 and val[0]+val[2]+val[5]+val[7] != target: return
            if step == 9 and val[0]+val[3]+val[6]+val[10] != target: return
            if step == 11 and sum(val[7:11]) != target: return
            if step == 12:
                if val[1]+val[5]+val[8]+val[11] != target: return
                if val[4]+val[6]+val[9]+val[11] != target: return
                if is_smallest(val):
                    ans[0] += 1
                return
                
            for i in range(12):
                if not used[i]:
                    if i > 0 and a[i] == a[i-1] and not used[i-1]: continue
                    used[i] = True
                    val[ORDER[step]] = a[i]
                    dfs(step + 1)
                    used[i] = False
                    
        dfs(0)
        print(ans[0])
except EOFError:
    pass

#Ex-9: 
try:
    t = int(input())
    # Pre-allocate counting array to prevent memory overallocation
    cnt = [0] * 1000005 
    
    for _ in range(t):
        n, m, k = map(int, input().split())
        a = [input().strip() for _ in range(n)]
        
        col_sum = [[0] * m for _ in range(n + 1)]
        for i in range(n):
            for j in range(m):
                col_sum[i+1][j] = col_sum[i][j] + int(a[i][j])
                
        total_rectangles = 0
        
        for r1 in range(1, n + 1):
            for r2 in range(r1, n + 1):
                current_sum = 0
                cnt[0] = 1
                
                for c in range(m):
                    current_sum += col_sum[r2][c] - col_sum[r1-1][c]
                    if current_sum >= k:
                        total_rectangles += cnt[current_sum - k]
                    cnt[current_sum] += 1
                    
                current_sum = 0
                for c in range(m):
                    current_sum += col_sum[r2][c] - col_sum[r1-1][c]
                    cnt[current_sum] = 0
                cnt[0] = 0
                
        print(total_rectangles)
except EOFError:
    pass

#Ex-10:
digits = ['2', '3', '5', '7']
results = []

def is_valid(s):
    if s[-1] == '2': return False
    return all(d in s for d in digits)

def backtrack(target_length, current_str):
    if len(current_str) == target_length:
        if is_valid(current_str):
            results.append(current_str)
        return
        
    for d in digits:
        backtrack(target_length, current_str + d)

try:
    n = int(input())
    for length in range(4, n + 1):
        backtrack(length, "")
        
    for res in results:
        print(res)
except EOFError:
    pass