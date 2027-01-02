import math

if __name__ == '__main__':
    test = int(input())
    for _ in range(test):
        a = int(input())
        b = int(input())
        
        print(math.gcd(a, b))