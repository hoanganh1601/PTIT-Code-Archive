if __name__ == '__main__':
    test = int(input())
    for _ in range(test):
        n = int(input())
        sum = 0.0
        sign = 1
        
        start = 1 if n % 2 == 1 else 2
        
        for i in range(start, n + 1, 2):
            sum += sign / i
            sign = -sign
        print(f"{sum:.5f}")