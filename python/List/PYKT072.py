import sys
input = sys.stdin.readline

if __name__ == '__main__':
    n = int(input().strip())
    arr = [input().strip() for _ in range(n)]
    
    ans = float('inf')
    
    check = True
    for target in arr:        
        total = 0
        
        for s in arr:
            pos = (s + s).find(target)
            if pos == -1:
                print(-1)
                sys.exit()
            
            total += pos
        
        ans = min(ans, total)
    
    print(ans)         
                        