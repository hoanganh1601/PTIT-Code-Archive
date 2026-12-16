num = input()

while len(num) > 1:
    mid = len(num) // 2
    # print(num[:mid])
    total = int(num[:mid]) + int(num[mid:len(num) + 1])
    print(total)
    
    num = str(total)