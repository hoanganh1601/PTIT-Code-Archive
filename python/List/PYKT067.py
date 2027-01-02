import sys
from math import factorial
from itertools import permutations


if __name__ == '__main__':
    data = iter(map(int, sys.stdin.buffer.read().split()))
    test = next(data)
    for _ in range(test):
        n = next(data)
        print(factorial(n))
        for x in permutations(range(n, 0, -1)):
            print(*x, sep = "", end = " ")
        print()