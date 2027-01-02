if __name__ == '__main__':
    test = int(input())
    for _ in range(test):
        num = input()
        sum, product = 0, 1
        for i in range(len(num)):
            if i % 2 == 1:
                sum += int(num[i])
            else:
                if int(num[i]) == 0:
                    continue
                product *= int(num[i])
        
        print(product, sum, sep = " ")
                