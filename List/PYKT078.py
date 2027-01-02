import sys
input = sys.stdin.readline

if __name__ == '__main__':
    test = int(input())

    for _ in range(test):
        n, m = map(int, input().split())
        arr = list(map(int, input().split()))

        pos = arr.index(max(arr))
        arr.insert(pos, m)

        am = []
        duong = []

        for x in arr:
            if x < 0:
                am.append(x)
            else:
                duong.append(x)

        print(*(am + duong))