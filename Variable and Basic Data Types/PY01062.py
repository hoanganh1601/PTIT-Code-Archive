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

def valid(num):
    length = len(num)
    if not check_prime(length):
        return False
    cnt = 0
    for x in num:
        if x in ['2', '3', '5', '7']:
            cnt += 1
    
    return cnt > length // 2
    
if __name__ == '__main__':
    test = int(input())
    for _ in range(test):
        num = input()

        if valid(num):
            print("YES")
        else:
            print("NO")
        
        