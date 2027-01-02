if __name__ == '__main__':
    n = int(input())
    a = list(map(int, input().split()))

    for k in range(min(a), 0, -1):
        ans = 0

        for x in a:
            b = x // (k + 1) + 1

            if x // b != k:
                break

            ans += b

        else:
            print(ans)
            break