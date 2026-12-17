from datetime import datetime
import sys
input = sys.stdin.readline

class CaThi:
    def __init__(self, stt, ma, ten, ngay, gio, nhom):
        self.stt = f"T{stt:03d}"
        self.ma = ma
        self.ten = ten
        self.thoiGian = datetime.strptime(ngay + " " + gio, "%d/%m/%Y %H:%M")
        self.nhom = nhom
    
    def __str__(self):
        return f"{self.stt} {self.ma} {self.ten} {self.thoiGian:%d/%m/%Y %H:%M} {self.nhom}"

if __name__ == '__main__':
    n, m = map(int, input().strip().split())
    monHoc = {}
    ds = []
    
    for _ in range(n):
        ma = input().strip()
        ten = input().strip()
        monHoc[ma] = ten
    
    for i in range(1, m + 1):
        ma, ngay, gio, nhom = input().strip().split()
        ds.append(CaThi(i, ma, monHoc[ma], ngay, gio, nhom))
    
    ds.sort(key = lambda x : (x.thoiGian, x.ma))
    for p in ds:
        print(p)
        
    
        
        