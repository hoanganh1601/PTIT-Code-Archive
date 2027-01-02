if __name__ == '__main__':
    test = int(input())
    for _ in range(test):
        num = input().strip()
        tmp = input().strip()
        
        print(num.count(tmp))
        