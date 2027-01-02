if __name__ == '__main__':
    test = int(input())
    for _ in range(test):
        n, c, d = map(int, input().split())
        a = list(map(int, input().split()))
        
        a.sort(reverse = True)
        c1 = min(c, d)
        c2 = max(c, d)
        
        # c1 nguoi giau nhat vao khu nho
        # c2 nguoi tiep theo vao khu lon
        sum1 = sum(a[:c1])
        sum2 = sum(a[c1:c1+c2])
        
        ans = (sum1 / c1) + (sum2 / c2)
        print(f"{ans:.6f}")