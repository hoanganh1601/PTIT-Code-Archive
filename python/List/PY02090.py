import sys
popcount = getattr(int, "bit_count", lambda x: bin(x).count("1"))

def bit_count_top(rows, i, full, k, budget):
    # z, b, c, d, e đánh dấu các cột có tổng 0, 1, 2, 3, 4.
    ans = 0
    z = full
    b = c = d = e = 0
    for x in rows[i:]:
        if budget <= 0:
            return None
        y = ~x
        if k == 4:
            e = e & y | d & x
        if k >= 3:
            d = d & y | c & x
        if k >= 2:
            c = c & y | b & x
        b = b & y | z & x
        z &= y
        if not z | b | c | d | e:
            break
        # Mỗi bit biểu diễn một vị trí kết thúc của hình chữ nhật.
        p, q, r, s, t = (z, b, c, d, e)
        if k == 4:
            while p | q | r | s | t:
                budget -= 1
                ans += popcount(t)
                p <<= 1
                q <<= 1
                r <<= 1
                s <<= 1
                t <<= 1
                t = t & z | s & b | r & c | q & d | p & e
                s = s & z | r & b | q & c | p & d
                r = r & z | q & b | p & c
                q = q & z | p & b
                p &= z
        elif k == 3:
            while p | q | r | s:
                budget -= 1
                ans += popcount(s)
                p <<= 1
                q <<= 1
                r <<= 1
                s <<= 1
                s = s & z | r & b | q & c | p & d
                r = r & z | q & b | p & c
                q = q & z | p & b
                p &= z
        elif k == 2:
            while p | q | r:
                budget -= 1
                ans += popcount(r)
                p <<= 1
                q <<= 1
                r <<= 1
                r = r & z | q & b | p & c
                q = q & z | p & b
                p &= z
        else:
            while p | q:
                budget -= 1
                ans += popcount(q)
                p <<= 1
                q <<= 1
                q = q & z | p & b
                p &= z
    return ans

def sweep(a, n, m, k, pending):
    # Mỗi cột chỉ cần tối đa k + 1 số 1 đầu tiên từ hàng top.
    events = [[] for _ in range(n)]
    pos = [[] for _ in range(m + 2)]
    ans = 0
    for top in range(n - 1, -1, -1):
        for j, ch in enumerate(a[top], 1):
            if ch == '1':
                pos[j].append(top)
        if not pending[top]:
            continue
        cnt = [k + 1] * (m + 2)
        left = [0] * (m + 2)
        right = [0] * (m + 2)
        last = 0
        for j in range(1, m + 1):
            if pos[j]:
                left[j] = last
                right[last] = j
                last = j
                rows = pos[j][-k - 1:]
                cnt[j] = len(rows)
                for r in rows:
                    events[r].append(j)
        right[last] = m + 1
        left[m + 1] = last
        for r in range(n - 1, top - 1, -1):
            for j in events[r]:
                need = k - cnt[j] + 1
                L, R = (left[j], right[j])
                ways = [0] * (need + 2)
                p, q, s = (j, L, 0)
                while s <= need:
                    ways[s] = p - q
                    s += cnt[q]
                    p, q = (q, left[q])
                p, q, s = (j, R, need)
                change = 0
                while s >= 0:
                    change += (q - p) * (ways[s - 1] - ways[s])
                    s -= cnt[q]
                    p, q = (q, right[q])
                ans += change * (n - r)
                cnt[j] -= 1
                if cnt[j] == 0:
                    left[R] = L
                    right[L] = R
            events[r].clear()
    return ans

def solve(a, n, m, k):
    if sum((s.count('1') for s in a)) < k:
        return 0
    if n > m:
        a = [''.join(x) for x in zip(*a)]
        n, m = (m, n)
    rows = [int(s, 2) for s in a]
    full = (1 << m) - 1
    pending = [False] * n
    ans = 0
    i = 0
    while i < n:
        result = bit_count_top(rows, i, full, k, 2 * m + 100)
        if result is None:
            # Chuyển cả nhóm hàng sang cách quét nếu có quá nhiều độ rộng.
            end = min(n, i + 32)
            pending[i:end] = [True] * (end - i)
            i = end
        else:
            ans += result
            i += 1
    if any(pending):
        ans += sweep(a, n, m, k, pending)
    return ans
if __name__ == '__main__':
    input = sys.stdin.readline
    for _ in range(int(input())):
        n, m, k = map(int, input().split())
        a = [input().strip() for _ in range(n)]
        print(solve(a, n, m, k))
