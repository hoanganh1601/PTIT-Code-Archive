import sys

def cnt_up_to(num):
    if num <= 0:
        return [0] * 10

    cnt = [0] * 10
    p = 1
    
    while p <= num:
        low = num % p
        cur = (num // p) % 10
        high = num // (p * 10)
        
        for i in range(10):
            cnt[i] += high * p
            
            if cur > i:
                cnt[i] += p
            elif cur == i:
                cnt[i] += low + 1
        cnt[0] -= p
        p *= 10
    
    return cnt

if __name__ == '__main__':
    data = list(map(int, sys.stdin.read().split()))
    
    test = data[0]
    idx = 1
    
    for _ in range(test):
        if idx >= len(data):
            break
        
        a, b = data[idx], data[idx + 1]
        idx += 2
        
        # swap
        if a > b: a, b = b, a
        
        cntB = cnt_up_to(b)
        cntA = cnt_up_to(a - 1)
       
        ans = [cntB[i] - cntA[i] for i in range(10)]
        print(*ans)
        