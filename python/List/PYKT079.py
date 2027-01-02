import sys
input = sys.stdin.readline

if __name__ == '__main__':
    test = int(input())

    for _ in range(test):
        n = int(input())
        arr = set(map(int, input().split()))

        print(max(arr) - min(arr) + 1 - len(arr))