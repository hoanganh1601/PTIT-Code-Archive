import sys
from array import array

MASK = (1 << 20) - 1


def numbers(stream):
    # Đọc từng khối, giữ lại số đang đọc dở ở cuối khối.
    tail = b''
    while True:
        chunk = stream.read(131072)
        if not chunk:
            if tail:
                yield int(tail)
            return
        chunk = tail + chunk
        parts = chunk.split()
        tail = b'' if chunk[-1:].isspace() else parts.pop()
        yield from map(int, parts)


def ordered(bucket, bits):
    # Tách tiếp nếu một nhóm quá lớn để sắp xếp bằng list.
    if bits == 0:
        yield bucket
    elif len(bucket) <= 32768:
        yield sorted(bucket)
    else:
        if min(bucket) >> 20 == max(bucket) >> 20:
            yield bucket
            return
        shift = max(0, bits - 9)
        groups = [array('Q') for _ in range(512)]
        for t in bucket:
            groups[(t >> (20 + shift)) & 511].append(t)
        for group in groups:
            if group:
                yield from ordered(group, shift)


def find(p, x):
    while p[x] >= 0:
        y = p[x]
        if p[y] < 0:
            return y
        p[x] = p[y]
        x = p[x]
    return x


def finish(a, start, end, n, m, parent, rank):
    for k in range(start, end):
        x, y = divmod(a[k] & MASK, m)
        rank[x] = rank[n + y] = rank[find(parent, x)]


def process(a, n, m, rank, parent, seen):
    # Đỉnh 0..n-1 biểu diễn hàng, n..n+m-1 biểu diễn cột.
    last = -1
    start = 0
    changed = False
    for i, t in enumerate(a):
        v = t >> 20
        if v != last:
            if changed:
                finish(a, start, i, n, m, parent, rank)
                changed = False
            last = v
            start = i

            # Ô đầu tiên nhận hạng nhỏ nhất hợp lệ ngay lập tức.
            r, c = divmod(t & MASK, m)
            c += n
            u, w = rank[r], rank[c]
            rank[r] = rank[c] = (u if u > w else w) + 1
            continue

        # Chỉ cần DSU khi giá trị v xuất hiện lần thứ hai.
        if i == start + 1:
            seen[r] = seen[c] = v
            parent[r], parent[c] = -2, r

        x, y = divmod(t & MASK, m)
        y += n

        # Hàng và cột đều mới gặp giá trị v lần đầu.
        if seen[x] != v and seen[y] != v:
            seen[x] = seen[y] = v
            parent[x], parent[y] = -2, x
            u, w = rank[x], rank[y]
            rank[x] = rank[y] = (u if u > w else w) + 1
            continue

        # Mỗi hàng/cột chỉ tăng hạng một lần cho cùng giá trị v.
        if seen[x] != v:
            seen[x] = v
            parent[x] = -1
            rank[x] += 1
        else:
            x = find(parent, x)

        if seen[y] != v:
            seen[y] = v
            parent[y] = -1
            rank[y] += 1
        else:
            y = find(parent, y)

        if x != y:
            # Gộp theo kích thước, giữ hạng lớn hơn tại gốc.
            if parent[x] > parent[y]:
                x, y = y, x
            parent[x] += parent[y]
            parent[y] = x
            if rank[x] != rank[y]:
                changed = True
                if rank[x] < rank[y]:
                    rank[x] = rank[y]

    if changed:
        finish(a, start, len(a), n, m, parent, rank)


def solve(n, m, values):
    if n == 1 or m == 1:
        a = sorted(values)
        return 1 + sum(a[i] != a[i - 1] for i in range(1, len(a)))

    raw = array('I', values)
    shift = max(0, max(raw).bit_length() - 9)
    buckets = [array('Q') for _ in range(512)]
    for i, v in enumerate(raw):
        # 20 bit thấp lưu chỉ số ô, các bit còn lại lưu giá trị.
        buckets[v >> shift].append((v << 20) | i)
    del raw

    size = n + m
    if size <= 50000:
        rank = [0] * size
        parent = [-1] * size
        seen = [-1] * size
    else:
        rank = array('i', [0]) * size
        parent = array('i', [-1]) * size
        seen = array('i', [-1]) * size

    for bucket in buckets:
        if bucket:
            for a in ordered(bucket, shift):
                process(a, n, m, rank, parent, seen)
    return max(rank)


if __name__ == '__main__':
    data = numbers(sys.stdin.buffer)
    n, m = next(data), next(data)
    print(solve(n, m, data))
