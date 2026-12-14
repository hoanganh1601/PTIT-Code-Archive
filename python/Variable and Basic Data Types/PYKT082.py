def convert(num):
    score = [39, 37, 35, 33, 30, 27, 23, 20, 16, 13, 10, 7, 5, 3]
    for i in range(len(score)):
        if num >= score[i]:
            return 9.0 - 0.5 * i 

    return 0.0

if __name__ == '__main__':
    test = int(input())
    for _ in range(test):
        arr = list(map(float, input().split()))
        
        arr[0] = convert(arr[0])
        arr[1] = convert(arr[1])
        
        avg = sum(arr) / 4
        res = int(avg)
        tmp = avg - res
        
        if tmp >= 0.75:
            res += 1
        elif tmp >= 0.25:
            res += 0.5
            
        print(f"{res:.1f}")    