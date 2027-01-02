MOD = 10 ** 9 + 7

if __name__ == '__main__':
    test = int(input())
    for _ in range(test):
        n, k = map(int, input().split())
        if k == 0:
            print(n % MOD)
            continue
        
        d = k + 1
        # y[i] = 1^k + 2^k + ... + i^k
        
        y = [0] * (d + 1)
        for i in range(1, d + 1):
            y[i] = (y[i - 1] + pow(i, k, MOD)) % MOD
        
        if n <= d:
            print(y[n])
            continue
            
        pref = [0] * (d + 1)
        suff = [0] * (d + 1)
        
        pref[0] = n % MOD
        for i in range(1, d + 1):
            pref[i] = (pref[i - 1] * ((n - i) % MOD)) % MOD
        
        suff[d] = (n - d) % MOD
        for i in range(d - 1, -1, -1):
            suff[i] = (suff[i + 1] * ((n - i) % MOD)) % MOD
        
        fact = [1] * (d + 1)
        for i in range(1, d + 1):
            fact[i] = (fact[i - 1] * i) % MOD
            
        ans = 0
        for i in range(d + 1):
            num = 1
            if i > 0:
                num = (num * pref[i - 1]) % MOD
            if i < d:
                num = (num * suff[i + 1]) % MOD
            
            den = (fact[i] * fact[d - i]) % MOD
            if (d - i) % 2 != 0:
                den = (-den) % MOD
            
            term = y[i] * num % MOD * pow(den, MOD - 2, MOD) % MOD
            ans = (ans + term) % MOD
        
        print((ans + MOD) % MOD)