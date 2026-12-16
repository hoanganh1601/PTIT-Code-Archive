import math

def checkPrime(num):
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

if __name__ == "__main__":
    n = int(input())    
    arr = list(map(int, input().split())) 
    
    seen = {}
    for x in arr:
        if checkPrime(x):
            seen[x] = seen.get(x, 0) + 1
    
    for x, y in seen.items():
        print(x, y, sep = " ")    
    