if __name__ == '__main__':
    num = input()
    if len(num) % 2 == 1:
        num = num[0:len(num) - 1]
    
    arr = set()
    for i in range(0, len(num), 2):
        tmp = num[i:i+2]
        arr.add(int(tmp))
    # print(arr)
    b = sorted(list(arr))
    print(*b)        