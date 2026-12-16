def sumDigit(num):
    return sum(int(x) for x in str(num))

if __name__ == '__main__':
    test = int(input())
    for _ in range(test):
        n = int(input())
        arr = list(map(int, input().split()))
        
        arr.sort(key = lambda x : (sumDigit(x), x))
        print(*arr)