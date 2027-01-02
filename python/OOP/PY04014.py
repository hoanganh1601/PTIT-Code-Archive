import sys 
from decimal import Decimal, ROUND_HALF_UP
input = sys.stdin.readline

class HocSinh:
    def __init__(self, stt, ten):
        self.stt = f"HS{stt:02d}"
        self.ten = ten
        self.diemTB = 0.0
    
    def tinhDiemTB(self, arr):
        total = sum(arr) + arr[0] + arr[1] # toan va van tinh 2 lan
        self.diemTB = (total / 12).quantize(Decimal('0.1'), ROUND_HALF_UP)
    
    def getXepLoai(self):
        if self.diemTB >= 9:
            return "XUAT SAC"
        elif self.diemTB >= 8:
            return "GIOI"
        elif self.diemTB >= 7:
            return "KHA"
        elif self.diemTB >= 5:
            return "TB"
        return "YEU"
    
    def __str__(self):
        return f"{self.stt} {self.ten} {self.diemTB:.1f} {self.getXepLoai()}"

if __name__ == '__main__':
    n = int(input())
    
    ds = []
    for i in range(n):
        name = input().strip()
        arr = list(map(Decimal, input().strip().split()))
        hs = HocSinh(i + 1, name)
        hs.tinhDiemTB(arr)
        ds.append(hs)
    
    ds.sort(key = lambda x : (-x.diemTB, x.stt))
    for hs in ds:
        print(hs)
    
    
    
    