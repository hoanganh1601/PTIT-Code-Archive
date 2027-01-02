def productDigit(num):
    res = 1
    for x in str(num):
        res *= int(x)
        
    return res

if __name__ == '__main__':
    test = int(input())
    for _ in range(test):
        n = int(input())
        arr = list(map(int, input().split()))
        
        arr.sort(key = lambda x : (productDigit(x), x))
        print(*arr)