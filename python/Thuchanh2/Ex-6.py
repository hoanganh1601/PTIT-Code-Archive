if __name__ == '__main__':
    n = int(input())
    arr = list(map(int, input().split()))
    
    min_steps = 1e9
    value = -1
    
    for num in arr:
        cur_steps = sum(abs(x - num) for x in arr)
        if cur_steps < min_steps:
            min_steps = cur_steps
            value = num
    
    print(min_steps, value, end = " ")