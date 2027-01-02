from math import comb


def solve(n, k):
    ans = 1 if k == 1 else 0

    if n == 0:
        return ans

    s = bin(n)[2:]
    m = len(s)

    for length in range(1, m):
        ans += comb(length - 1, k)

    for i in range(1, m):
        if s[i] == '1':
            if k > 0:
                ans += comb(m - i - 1, k - 1)
        else:
            k -= 1
            if k < 0:
                return ans

    return ans + (k == 0)


if __name__ == '__main__':
    t = int(input())

    for _ in range(t):
        n, k = map(int, input().split())
        print(solve(n, k))