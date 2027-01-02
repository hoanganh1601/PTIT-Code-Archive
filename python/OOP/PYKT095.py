import sys
from decimal import Decimal, ROUND_HALF_UP
input = sys.stdin.readline


class KhachHang:
    dinhMuc = {
        'A': 100,
        'B': 500,
        'C': 200
    }

    def __init__(self, stt, ten, loaiHo, dau, cuoi):
        self.stt = f"KH{stt:02d}"
        self.loaiHo = loaiHo
        self.ten = self.chuanHoa(ten)
        self.soDien = cuoi - dau
        self.trongDM = self.tinhTrong()
        self.vuotDM = self.tinhVuot()
        self.Vat = self.tinhVat()
        
        self.tong = self.trongDM + self.vuotDM + self.Vat
        
    def chuanHoa(self, ten):
        return " ".join(ten.split()).title()
    
    def tinhTrong(self):
        check = self.dinhMuc[self.loaiHo]
        if self.soDien < check:
            return self.soDien * 450
        else:
            return check * 450
        
    def tinhVuot(self):
        check = self.dinhMuc[self.loaiHo]
        if self.soDien > check:
            return (self.soDien - check) * 1000
        return 0
    
    def tinhVat(self):
        return Decimal(self.vuotDM / 20).quantize(Decimal('1'), ROUND_HALF_UP)

    def __str__(self):
        return f"{self.stt} {self.ten} {self.trongDM} {self.vuotDM} {self.Vat} {self.tong}"
    

if __name__ == '__main__':
    n = int(input().strip())
    ds = []
    
    for i in range(n):
        ten = input().strip()
        arr = input().strip().split()
        loai = arr[0]
        dau, cuoi = int(arr[1]), int(arr[2])
        
        ds.append(KhachHang(i + 1, ten, loai, dau, cuoi))
    
    ds.sort(key = lambda x : (-x.tong))
    for kh in ds:
        print(kh)