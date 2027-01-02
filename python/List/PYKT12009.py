import sys
from itertools import accumulate

def solve(s):
    st = []

    # Xây dựng bao lồi dưới
    for i, y in enumerate(s):
        while len(st) >= 2:
            l, r = st[-2], st[-1]

            if (s[r] - s[l]) * (i - r) < (y - s[r]) * (r - l):
                break

            st.pop()

        st.append(i)

    ans = 0
    l = 0

    # Tìm khoảng cách lớn nhất theo phương thẳng đứng
    for r in st[1:]:
        width = r - l
        height = s[r] - s[l]
        best = 0

        for i in range(l + 1, r):
            val = (s[i] - s[l]) * width - height * (i - l)

            if val > best:
                best = val

        ans = max(ans, best / width)
        l = r

    return ans

if __name__ == '__main__':
    data = iter(map(int, sys.stdin.buffer.read().split()))

    n = next(data)

    s = [0]
    s.extend(accumulate(data))

    ans = max(solve(s), solve([-x for x in s]))

    print(f"{ans:.6f}")