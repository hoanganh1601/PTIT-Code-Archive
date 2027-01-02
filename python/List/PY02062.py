import sys
from itertools import islice

def numbers():
    for line in sys.stdin.buffer:
        yield from map(int, line.split())

def check(a):
    n = len(a)
    prev = [-1] * n
    nxt = [n] * n
    last = {}

    for i, x in enumerate(a):
        p = last.get(x, -1)
        prev[i] = p
        if p != -1:
            nxt[p] = i
        last[x] = i

    # Quét từ hai đầu để tìm một giá trị xuất hiện đúng một lần.
    stack = [(0, n - 1)]

    while stack:
        l, r = stack.pop()
        if l >= r:
            continue

        i, j = l, r
        while i <= j:
            if prev[i] < l and nxt[i] > r:
                k = i
                break
            if prev[j] < l and nxt[j] > r:
                k = j
                break
            i += 1
            j -= 1
        else:
            # Chỉ các đoạn ngắn hơn n mới bắt buộc có phần tử duy nhất.
            if l == 0 and r == n - 1:
                stack.extend([(0, n - 2), (1, n - 1)])
                continue
            return False

        # Mọi đoạn con chứa k đều hợp lệ, chỉ cần xét hai bên.
        if k - l >= 2:
            stack.append((l, k - 1))
        if r - k >= 2:
            stack.append((k + 1, r))

    return True

data = numbers()
for _ in range(next(data)):
    n = next(data)
    a = list(islice(data, n))
    print("YES" if check(a) else "NO")
