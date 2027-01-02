import sys
input = sys.stdin.readline

class NguoiChoi:
    def __init__(self, ma, ten, gioVao, gioRa):
        self.ma = ma
        self.ten = ten
        
        self.gioVao = self.soPhut(gioVao)
        self.giaRa = self.soPhut(gioRa)
        
        self.tongSoPhut = self.giaRa - self.gioVao
        
    def soPhut(self, thoiGian):
        h, m = map(int, thoiGian.split(':'))
        return h * 60 + m
    
    def __str__(self):
        gio = self.tongSoPhut // 60
        phut = self.tongSoPhut % 60
        
        return f"{self.ma}  {self.ten} {gio} gio {phut} phut"

if __name__ == '__main__':
    
    n = int(input().strip())
    ds = []
    
    for _ in range(n):
        ma = input().strip()
        ten = input().strip()
        gioVao = input().strip()
        gioRa = input().strip()
        
        ds.append(NguoiChoi(ma, ten, gioVao, gioRa))
    
    ds.sort(key = lambda x : (-x.tongSoPhut))
    
    for ng in ds:
        print(ng)