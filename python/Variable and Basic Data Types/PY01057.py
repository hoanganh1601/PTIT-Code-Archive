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
    for i in range(len(num)):
        if check_prime(i) != check_prime(int(num[i])):
            return False
    
    return True
    
        

if __name__ == '__main__':
    test = int(input())
    for _ in range(test):
        num = input()
        if valid(num):
            print("YES")
        else:
            print("NO")