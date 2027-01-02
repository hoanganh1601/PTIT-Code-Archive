import sys
input = sys.stdin.readline

def count(n):
    res = [0] * 10
    p = 1

    while p <= n:
        high = n // (p * 10)
        cur = n // p % 10
        low = n % p

        for d in range(10):
            res[d] += high * p

            if d < cur:
                res[d] += p
            elif d == cur:
                res[d] += low + 1

        res[0] -= p
        p *= 10

    return res

if __name__ == '__main__':
    test = int(input())

    for _ in range(test):
        a, b = map(int, input().split())

        l = count(a - 1)
        r = count(b)

        print(*[r[i] - l[i] for i in range(10)])