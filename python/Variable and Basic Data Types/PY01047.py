import math

def check_prime(num):
    if num < 2:
        return False
    elif num == 2 or num == 3: 
        return True
    elif num % 2 == 0 or num % 3 == 0:
        return False
    else:
        for i in range(5, math.isqrt(num) + 1, 6):
            if num % i == 0 or num % (i + 2) == 0:
                return False
    return True

if __name__ == '__main__':
    test = int(input())
    for _ in range(test):
        num = input()
        last_four_digits = int(num[len(num) - 4:])
        # print(last_four_digits)
        if check_prime(last_four_digits):
            print("YES")
        else:
            print("NO")