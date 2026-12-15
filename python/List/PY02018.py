if __name__ == '__main__':
    n = int(input())
    arr = list(map(int, input().split()))
    
    minVal, maxVal = min(arr), max(arr)
    
    check = False
    for num in range(minVal, maxVal + 1):
        if num not in arr:
            print(num)
            check = True
            break
    
    if not check:
        print(maxVal + 1)