if __name__ == '__main__':
    test = int(input())
    for _ in range(test):
        num = int(input())
        res = 1
        
        for x in str(num):
            if x != '0':
                res *= int(x)
        
        print(res)