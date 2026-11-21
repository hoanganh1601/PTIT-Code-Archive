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
        first_num = num[:3]
        last_num = num[len(num) - 3:]
        # print(first_num, last_num, sep = " ")
        if check_prime(int(first_num)) and check_prime(int(last_num)):
            print("YES")
        else:
            print("NO")
        
        