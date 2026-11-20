def check(num):
    num = str(num)
    if len(num) <= 1:
        return False
    
    rev_num = num[::-1]
    return rev_num == num

if __name__ == '__main__':
    test = int(input())
    for _ in range(test):
        num = map(int, input())
        if check(sum(num)):
            print("YES")
        else:
            print("NO")