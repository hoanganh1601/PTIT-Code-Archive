import sys
input = sys.stdin.readline

if __name__ == '__main__':
    test = int(input())

    for _ in range(test):
        n, m = map(int, input().split())

        a = [list(map(int, input().split())) for _ in range(n)]
        b = [list(map(int, input().split())) for _ in range(3)]

        ans = 0

        for u in range(3):
            for v in range(3):
                s = 0

                for i in range(n - 2):
                    s += sum(a[i + u][v:v + m - 2])

                ans += s * b[u][v]

        print(ans)