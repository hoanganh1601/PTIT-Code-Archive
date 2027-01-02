def Try(n, maxVal):
    if n == 0:
        res.append("(" + " ".join(map(str, a)) + ")")
        return

    for i in range(min(n, maxVal), 0, -1):
        a.append(i)
        Try(n - i, i)
        a.pop()

if __name__ == '__main__':
    test = int(input())

    for _ in range(test):
        n = int(input())

        a = []
        res = []

        Try(n, n)

        print(len(res))
        print(*res)