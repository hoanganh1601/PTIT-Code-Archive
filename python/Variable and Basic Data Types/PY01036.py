if __name__ == '__main__':
    test = int(input())
    for i in range(test):
        n = int(input())
        res = 0.0
        
        start = 1 if n % 2 == 1 else 2
    
        for i in range(start, n + 1, 2):
            res += 1 / i
    
        print(f"{res:.6f}")
        