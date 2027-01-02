def check(n, k):
    arr = []

    while n > 0:
        arr.append(n % k)
        n //= k

    return arr == arr[::-1]


if __name__ == '__main__':
    a, b, m = map(int, input().split())

    ans = 0

    if a == 0:
        ans += 1

    for i in range(1, 2**11):
        s = bin(i)[2:]

        x = int(s + s[::-1], 2)
        y = int(s + s[:-1][::-1], 2)

        for n in (x, y):
            if a <= n <= b:
                for k in range(3, min(m, n) + 1):
                    if not check(n, k):
                        break
                else:
                    ans += 1

    print(ans)