import sys
input = sys.stdin.readline

if __name__ == '__main__':
    test = int(input())

    for _ in range(test):
        n = int(input())
        arr = []

        for i in range(n):
            l, r = map(int, input().split())
            arr.append((l, r))

        arr.sort(key=lambda x: (x[1], x[0]))

        last = 0
        ans = 0

        for l, r in arr:
            if l >= last:
                ans += 1
                last = r

        print(ans)