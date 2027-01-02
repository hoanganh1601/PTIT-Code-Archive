import math

def count(target):
    res = 0
    
    for n in range(2, math.isqrt(2 * target) + 1):
        check = 2 * target
        if check % n == 0:
            tmp = (2 * target) // n - n + 1
            if tmp % 2 == 0:
                res += 1
    
    return res


if __name__ == '__main__':
    test = int(input())
    for _ in range(test):
        num = int(input())
        print(count(num))