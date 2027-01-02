import os
import sys
os.environ['OPENBLAS_NUM_THREADS'] = '1'
try:
    import numpy as np
except ImportError:
    np = None

P = 1000000007
PERIOD = 2 * (P + 1)
STEP = 32768


def tables():
    f = [0, 1]
    for _ in range(2, STEP + 1):
        f.append((f[-1] + f[-2]) % P)
    a, b = f[STEP], f[STEP - 1]
    A, B = [0], [1]
    for _ in range(PERIOD // STEP):
        u, v = A[-1], B[-1]
        A.append(((a + b) * u + a * v) % P)
        B.append((a * u + b * v) % P)
    return f, A, B


def fast():
    # Bảng cặp Fibonacci bằng cách nhân đôi chiều dài từng bước.
    def table(size, s, t):
        A = np.empty(size, dtype=np.int64)
        B = np.empty(size, dtype=np.int64)
        A[0], B[0] = 0, 1
        j = 1
        while j < size:
            count = min(j, size - j)
            u, v = A[:count], B[:count]
            A[j:j+count] = ((s+t)*u + s*v) % P
            B[j:j+count] = (s*u + t*v) % P
            s, t = s * (s + 2*t) % P, (s*s + t*t) % P
            j *= 2
        return A, B

    f, ff = table(STEP+1, 1, 0)
    g, h = table(PERIOD//STEP+1, int(f[-1]), int(ff[-1]))
    del ff

    def fib(t):
        # Trả về hai mảng F(t), F(t-1). Q^(2*(P+1)) = I với P = 10^9+7.
        t %= PERIOD
        q = t >> 15
        r = t & 32767
        a, b = g[q], h[q]
        u, v = f[r], f[r + 1]
        return (a * v + b * u) % P, (a * u + b * (v - u)) % P

    stream = sys.stdin.buffer
    n, m = map(int, stream.readline().split())
    arr = np.fromstring(b'0 ' + stream.readline(), dtype=np.int64, sep=' ')
    arr %= PERIOD
    # Đưa truy vấn loại 2 về cùng số trường với loại 1.
    text = b'\n' + stream.read()
    data = np.fromstring(text.replace(b'\n2 ', b'\n2 0 '), dtype=np.int64, sep=' ')
    if data.size != m * 4:
        data = np.fromstring(b' '.join(b'2 0 ' + s[1:] if s.startswith(b'2') else s
                                     for s in map(bytes.strip, text.splitlines()) if s),
                             dtype=np.int64, sep=' ')
    del text
    data = data.reshape(m, 4)
    query = data[:, 0] == 2
    # Bỏ mọi cập nhật sau câu hỏi cuối cùng.
    if not query.any():
        return
    m -= int(query[::-1].argmax())
    data, query = data[:m], query[:m]
    if query.all():
        u, _ = fib(arr)
        pref = u.cumsum()
        result = (pref[data[:, 3]] - pref[data[:, 2]-1]) % P
        sys.stdout.write('\n'.join(map(str, result)) + '\n')
        return

    # Mỗi truy vấn tạo hai sự kiện tiền tố tại L-1 và R.
    pos = np.empty(2*m, dtype=np.int32)
    pos[::2] = np.where(query, data[:, 2], data[:, 1]) - 1
    pos[1::2] = np.where(query, data[:, 3], data[:, 2])
    delta = np.empty(2*m, dtype=np.int64)
    delta[1::2] = np.where(query, 0, data[:, 3] % PERIOD)
    delta[::2] = -delta[1::2]
    del data

    a, b = fib(arr)
    fa = np.empty(n + 2, dtype=np.int64)
    fb = np.empty(n + 2, dtype=np.int64)
    fa[0] = fb[0] = 0
    np.cumsum(a, out=fa[1:])
    np.cumsum(b, out=fb[1:])
    del a, b
    U, V = fib(delta.copy())
    V -= 1

    # E,D là cặp tổng ngay trước khi sự kiện được thực hiện.
    E = np.empty(2*m, dtype=np.int64)
    D = np.empty(2*m, dtype=np.int64)
    tmp = np.empty(2*m + 1, dtype=np.int64)
    tmp[0] = 0
    z = pos.argsort(kind='stable')
    s = pos[z]
    count = np.bincount(pos)
    start = count.cumsum() - count
    np.cumsum(delta[z], out=tmp[1:])
    E[z], D[z] = fib(arr[s] + tmp[:-1] - tmp[start[s]])
    del s, start, z, arr, count

    for bit in range(n.bit_length()):
        # Ghép các cặp đoạn, giữ nguyên thứ tự thời gian trong mỗi đoạn.
        width = 1 << bit
        part = (pos >> (bit + 1)).astype(np.uint16)
        z = part.argsort(kind='stable')
        key = part[z]
        count = np.bincount(part)
        start = count.cumsum() - count
        flag = (pos[z] >> bit) & 1
        inc = delta[z] * flag
        np.cumsum(inc, out=tmp[1:])
        # Xét các lần dịch khác 0, dùng lại kết quả giữa hai lần dịch.
        nz = np.flatnonzero(inc)
        lookup = np.empty(z.size + 1, dtype=np.int32)
        lookup[0] = 0
        np.cumsum(inc != 0, out=lookup[1:])
        idx = lookup[:-1]
        sh = tmp[nz+1] - tmp[start][key[nz]]
        a, b = fib(sh)
        idx = np.where(idx == lookup[start][key], 0, idx)
        a = np.concatenate(([0], a))[idx]
        b = np.concatenate(([1], b))[idx]
        del lookup, idx, nz, inc
        left = np.flatnonzero(flag == 0)
        right = np.flatnonzero(flag)
        j = z[left]
        k = z[right]
        del flag, part, count, z
        u, v = E[j], D[j]
        c, d = U[j], V[j]

        # Tính tổng nửa trái trước khi dịch, cộng thay đổi từ các
        # cập nhật kết thúc ở chính nửa trái (Q^delta - I).
        offset = np.arange(start.size) << (bit + 1)
        mid = np.minimum(offset + width, n+1)
        idx = key[right]
        tmp.fill(0)
        tmp[1:][left] = ((c + d) * u + c * v) % P
        np.cumsum(tmp, out=tmp)
        base = fa[mid] - fa[offset] - tmp[start]
        x = (tmp[right] + base[idx]) % P

        tmp.fill(0)
        tmp[1:][left] = (c * u + d * v) % P
        np.cumsum(tmp, out=tmp)
        base = fb[mid] - fb[offset] - tmp[start]
        y = (tmp[right] + base[idx]) % P
        del c, d, key, offset, mid, base, start, idx

        c, d = a[left], b[left]
        E[j] = ((c + d) * u + c * v) % P
        D[j] = (c * u + d * v) % P
        c, d = a[right], b[right]
        E[k] = (E[k] + (c + d) * x + c * y) % P
        D[k] = (D[k] + c * x + d * y) % P
        del a, b, c, d, x, y, u, v, j, k, left, right

    ans = (E[1::2][query] - E[::2][query]) % P
    sys.stdout.write('\n'.join(map(str, ans)) + '\n')


def fallback():
    # Mỗi nút chỉ lưu tổng trên nửa trái và phép dịch của nửa đó.
    F, G, H = tables()
    p = P

    def fib(k):
        q, r = divmod(k % PERIOD, STEP)
        if q == 0:
            return F[r], F[r - 1] if r else 1
        a, b = G[q], H[q]
        u, v = F[r], F[r + 1]
        return (a*v + b*u) % p, (a*u + b*(v-u)) % p

    read = sys.stdin.buffer.readline
    n, m = map(int, read().split())
    N = 1 << n.bit_length()
    bottom = N >> 1
    pref = [0]
    aux = [0]
    u = v = 0
    for k in map(int, read().split()):
        a, b = fib(k)
        u += a
        v += b
        pref.append(u)
        aux.append(v)

    ans = []
    for _ in range(m):
        q = read().split()
        L, R = int(q[1]) - 1, int(q[2])
        if q[0] == b'1':
            k = int(q[3]) % PERIOD
            if k == 0:
                continue
            if pref is not None:
                # Chỉ dựng cây khi thực sự có cập nhật.
                S, T = [0] * N, [0] * N
                X, Y = [None] * bottom, [1] * bottom
                pref.extend([pref[-1]] * (N - n))
                aux.extend([aux[-1]] * (N - n))
                step, base = 1, bottom
                while base:
                    j = 0
                    for i in range(base, base * 2):
                        S[i] = (pref[j + step] - pref[j]) % p
                        T[i] = (aux[j + step] - aux[j]) % p
                        j += 2 * step
                    base >>= 1
                    step *= 2
                pref = aux = None

            # Dịch -k trên [1,L] và +k trên [1,R]. L đã trừ 1 ở trên.
            a, b = fib(k)
            c = a + b
            inv = (N + L, a, -c, -b) if k & 1 else (N + L, -a, c, b)
            for i, d, e, f in (inv, (N + R, a, b, c)):
                if i == N:
                    continue
                i //= i & -i
                u = v = 0
                while i > 1:
                    j = i >> 1
                    if i & 1:
                        # Đi lên từ phải: nửa trái được dịch trọn vẹn.
                        s, t = S[j], T[j]
                        ss = (f*s + d*t) % p
                        tt = (d*s + e*t) % p
                        S[j], T[j] = ss, tt
                        u += ss - s
                        v += tt - t
                        if j < bottom:
                            h = X[j]
                            if h is None:
                                X[j], Y[j] = d, e
                            else:
                                g = Y[j]
                                X[j] = (f*h + d*g) % p
                                Y[j] = (d*h + e*g) % p
                    else:
                        # Đi lên từ trái: chỉ cộng phần thay đổi đã tính.
                        h = X[j]
                        if h is not None:
                            g = Y[j]
                            u, v = ((h+g)*u + h*v) % p, (h*u + g*v) % p
                        S[j] += u
                        T[j] += v
                    i = j
        else:
            if pref is not None:
                ans.append(str((pref[R] - pref[L]) % p))
                continue
            diff = 0
            for i in (N + L, N + R):
                if i == N:
                    continue
                i = (i // (i & -i)) >> 1
                u, v = S[i], T[i]
                while i > 1:
                    j = i >> 1
                    if i & 1:
                        u += S[j]
                        v += T[j]
                    else:
                        h = X[j]
                        if h is not None:
                            g = Y[j]
                            u, v = ((h+g)*u + h*v) % p, (h*u + g*v) % p
                    i = j
                diff = u - diff
            ans.append(str(diff % p))

    if ans:
        sys.stdout.write('\n'.join(ans) + '\n')


if __name__ == '__main__':
    if np is None:
        fallback()
    else:
        fast()
