if __name__ == "__main__":
    test = int(input())
    for _ in range(test):
        n, p = map(int, input().split())
        tmp = p
        res = 0
        while True:
            res += n // p
            p *= tmp
            if p > n:
                break
        
        print(res)