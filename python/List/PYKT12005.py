import sys
input = sys.stdin.buffer.readline

if __name__ == '__main__':
    test = int(input())

    for _ in range(test):
        n, c, d = map(int, input().split())
        arr = list(map(int, input().split()))

        arr.sort(reverse=True)

        if c > d:
            c, d = d, c

        tb1 = sum(arr[:c]) / c
        tb2 = sum(arr[c:c + d]) / d

        print(f"{tb1 + tb2:.6f}")