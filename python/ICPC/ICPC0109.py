import sys
import re
from itertools import islice

read = sys.stdin.buffer.readline
DIGITS = bytes.maketrans(b'0123456789\t\r\n\v\f', b'##########     ')


def scan(s):
    a = b = c = 10**9
    i = 0
    while i < len(s):
        j = s.find(b' ', i + 65536)
        if j < 0:
            j = len(s)
        for x in map(int, s[i:j].split()):
            if x < c:
                if x < a:
                    a, b, c = x, a, b
                elif x < b:
                    b, c = x, b
                else:
                    c = x
        i = j + 1
    return a + b + c


def take(vals, need):
    total = 0
    for _ in range(need):
        x = min(vals)
        total += x
        vals.remove(x)
    return total


def fixed(s, high):
    pick = max if high else min
    best = []
    i = 0
    while i < len(s):
        j = s.find(b' ', i + 65536)
        if j == -1:
            j = len(s)
        block = s[i:j].split()
        for _ in range(min(3, len(block))):
            v = pick(block)
            if len(best) == 3 and pick(v, best[-1]) == best[-1]:
                break
            block.remove(v)
            if len(best) == 3:
                best.pop()
            best.append(v)
            p = len(best) - 1
            while p and pick(v, best[p-1]) != best[p-1]:
                best[p] = best[p-1]
                p -= 1
            best[p] = v
        i = j + 1
    return sum(map(int, best))


def solve(s, n):
    if len(s) < 16384:
        return scan(s)

    if b'\t' in s or b'\v' in s or b'\f' in s:
        s = s.translate(bytes.maketrans(b'\t\v\f', b'   '))
    neg = b'-' in s
    stride, rem = divmod(len(s), n)
    if rem == 0 and s.endswith(b'\n') and 2 <= stride <= 12:
        if (s[stride-1:-1:stride].count(b' ') == n-1 and
                (not neg or s[::stride].count(b'-') == n) and
                s.count(b' ') == n-1 and b'+' not in s and
                b'\r' not in s):
            return fixed(s, neg)
    if neg:
        if not s.endswith(b'\n'):
            s += b' '
        if re.search(rb'-0', s):
            return scan(s)
        sample = s[:8192].rpartition(b' ')[0]
        lo = min(map(int, sample.split()), default=0)
        width = len(str(-lo)) if lo < 0 else 1
       
       
        if lo <= -99000000:
            count = s.count(b'-100000000')
            if count >= 3:
                return -300000000
            it = re.finditer(rb'-999[0-9]{5}', s)
            vals = [int(m[0]) for m in islice(it, 16384)]
            if 3 - count <= len(vals) < 16384:
                return take(vals, 3 - count) - count * 100000000
    else:
        if b'+' in s:
            return scan(s)
        width = 0
        s = b''.join((b' ', s, b' '))
        if re.search(rb' 0[0-9]', s):
            return scan(s)

    mask = s.translate(DIGITS)
    while neg and width < 9 and re.search(b'-' + b'#' * (width + 1), mask):
        width += 1

    need = 3
    ans = 0
    sign = b'-' if neg else b' '
    for k in (range(width, 0, -1) if neg else range(1, 10)):
        search = re.compile(sign + b'#' * k + b' ').search
        group = []
        p = 0
        while len(group) < 512:
            match = search(mask, p)
            if match is None:
                break
            p = match.end() - 1
            group.append(int(s[match.start():p]))
        if len(group) < need:
            ans += sum(group)
            need -= len(group)
            continue
        if len(group) < 512:
            return ans + take(group, need)

        if neg and group.count(group[0]) == len(group):
            word = str(group[0]).encode() + b' '
            if s.count(word) == mask.count(sign + b'#' * k + b' '):
                return ans + need * group[0]

        if neg:
            ideal = -min(10**k - 1, 100000000)
        else:
            ideal = 10**(k-1) if k > 1 else 0
        if group.count(ideal) >= need:
            return ans + ideal * need
        
        
        key = str(abs(ideal)).encode()
        for size in range(min(3, k), 0, -1):
            if size == 1 and k > 1 and not any(str(abs(v)).encode().startswith(key[:1]) for v in group):
                break
            prefix = sign + key[:size]
            pattern = prefix + rb'[0-9]{%d}(?=\s|$)' % (k-size)
            it = re.finditer(pattern, s)
            vals = [int(m[0]) for m in islice(it, 16384)]
            if len(vals) >= need:
                if len(vals) < 16384 or size == k:
                    return ans + take(vals, need)
                break
        return scan(s)
    return scan(s)


for _ in range(int(read())):
    n = int(read())
    print(solve(read(), n))