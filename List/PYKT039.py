import sys

if __name__ == '__main__':
    test = int(input())
    data = iter(map(int, sys.stdin.read().split()))
    
    for _ in range(test):
        n = next(data)
        a = [next(data) for _ in range(n)]
        b = [next(data) for _ in range(n)]
        
        a.sort()
        b.sort()
        
        check = True
        for i in range(n):
            if a[i] > b[i]:
                check = False
                break
        
        if check:
            print("YES")
        else:
            print("NO")