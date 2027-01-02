if __name__ == '__main__':
    test = int(input())
    
    for _ in range(test):
        a = list(map(int, input().split()))
        b = list(map(int, input().split()))
        
        # cung chieu
        if len(a) != len(b):
            print("INVALID")
        else:
            set_a = set(a)
            set_b = set(b)
            giao = set_a & set_b
            hop = set_a | set_b
        
            ans = 0
            if len(hop) != 0:
                ans = len(giao) / len(hop)
            print(f"{ans:.5f}")