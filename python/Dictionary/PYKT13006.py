import sys
input = sys.stdin.readline

def mul(a, b, c, d):
    return (a*c + 5*b*d) % 1000, (a*d + b*c) % 1000

def solve(n):
    a, b = 1, 0
    x, y = 3, 1

    while n > 0:
        if n % 2 == 1:
            a, b = mul(a, b, x, y)

        x, y = mul(x, y, x, y)
        n //= 2

    return (2*a - 1) % 1000

if __name__ == '__main__':
    test = int(input())

    for i in range(1, test + 1):
        n = int(input())

        print(f"Case #{i}: {solve(n):03d}")