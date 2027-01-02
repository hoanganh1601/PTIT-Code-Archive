import math

if __name__ == '__main__':
    test = int(input())

    for _ in range(test):
        s = input().strip()
        total = 0

        for c in s:
            total += math.factorial(int(c))

        print("Yes" if total == int(s) else "No")