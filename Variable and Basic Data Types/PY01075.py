import math

if __name__ == '__main__':
    
    test = int(input())
    for _ in range(test):
        n = int(input())
        a = list(map(int, input().split()))
        c = list(map(int, input().split()))
        
        dp = {0: 0}
        
        for i in range(n):
            tmp = dp.copy()
            for g, cost in dp.items():
                new_g = math.gcd(g, a[i])
                new_cost = cost + c[i]
                
                if new_g not in tmp or new_cost < tmp[new_g]:
                    tmp[new_g] = new_cost
            dp = tmp
        
        print(dp.get(1, -1))