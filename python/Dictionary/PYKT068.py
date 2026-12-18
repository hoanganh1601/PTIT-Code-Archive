import sys
input = sys.stdin.readline

if __name__ == '__main__':
    test = int(input().strip())
    ds = {}
    for _ in range(test):
        ma = input().strip()
        mon = input().strip()
        hinhThuc = input().strip()
        
        ds[ma] = (mon, hinhThuc)
    
    a = sorted(ds.items(), key = lambda x : (x[0]))
    
    for ma, (mon, hinhThuc) in a:
        print(ma, mon, hinhThuc, sep = " ")