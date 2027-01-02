import sys

if __name__ == '__main__':
    data = iter(map(int, sys.stdin.buffer.read().split()))

    n = next(data)
    a = {next(data) for _ in range(n)}

    check = True

    for i in range(1, max(a) + 1):
        if i not in a:
            print(i)
            check = False

    if check:
        print("Excellent!")