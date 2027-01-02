import sys
input = sys.stdin.readline

def count_ones(n):
    total = 0
    p = 1

    while p < n:
        q, r = divmod(n, 2 * p)

        total += q * p + max(0, r - p)

        p *= 2

    return total

def solve(a, b):
    total = 0

    for k in range(a.bit_length(), b.bit_length() + 1):
        l = max(a, 1 << (k - 1))
        r = min(b, (1 << k) - 1)

        ones = count_ones(r + 1) - count_ones(l)

        total += ones / k

    return total / (b - a + 1)

if __name__ == '__main__':
    test = int(input())

    for _ in range(test):
        a, b = map(int, input().split())

        print(f"{solve(a, b):.5f}")