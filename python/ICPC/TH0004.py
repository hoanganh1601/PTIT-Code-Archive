import sys

if __name__ == '__main__':
    data = sys.stdin.buffer
    n, k = map(int, data.readline().split())

    ans = sum(1 for x in map(int, data) if x % k == 0)
    print(ans)