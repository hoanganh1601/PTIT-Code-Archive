import sys
input = sys.stdin.readline

if __name__ == '__main__':
    test = int(input())

    for _ in range(test):
        m, n = map(int, input().split())

        ans = 0
        prev = [0] * n

        for i in range(m):
            a = list(map(int, input().split()))
            left = 0

            for j in range(n):
                if a[j] > 0:
                    ans += 2

                ans += abs(a[j] - left)
                ans += abs(a[j] - prev[j])

                left = a[j]

            ans += left

            prev = a

        ans += sum(prev)

        print(ans)