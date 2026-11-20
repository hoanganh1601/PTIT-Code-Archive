def valid(num):
    length = len(num)
    if length % 2 == 0:
        return False
    
    if num[0] == num[1]:
        return False
    
    for i in range(2, length, 2):
        if num[i] != num[i - 2]:
            return False
    
    return True

if __name__ == '__main__':
    test = int(input())
    for _ in range(test):
        num = input()
        if valid(num):
            print("YES")
        else:
            print("NO")
        