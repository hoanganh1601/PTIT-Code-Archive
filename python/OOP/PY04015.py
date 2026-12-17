import sys
from decimal import Decimal, ROUND_HALF_UP
input = sys.stdin.readline
import sys
from decimal import Decimal, ROUND_HALF

class KhachHang:
    def __init__(self, stt, ten, cu, moi):
        self.stt = f"KH{stt:02d}"
        self.ten = ten
        self.soKhoi = moi - cu
        self.tongTien = self.tinhTien()
    
    def tinhTien(self):
        tmp = 0
        heSo = 0
        if self.soKhoi <= 50:
            tmp = self.soKhoi * 100
            heSo = Decimal('1.02')
        elif self.soKhoi <= 100:
            tmp = 50 * 100 + (self.soKhoi - 50) * 150
            heSo = Decimal('1.03')
        else:
            tmp = 50 * 100 + 50 * 150 + (self.soKhoi - 100) * 200
            heSo = Decimal('1.05')
        
        return (tmp * heSo).quantize(Decimal('1'), ROUND_HALF_UP)
    
    def __str__(self):
        return f"{self.stt} {self.ten} {self.tongTien}"
        

if __name__ == "__main__":
    n = int(input().strip())
    ds = []
    
    for i in range(n):
        name = input().strip()
        cu = int(input().strip())
        moi = int(input().strip()) 
        
        kh = KhachHang(i + 1, name, cu, moi)
        ds.append(kh)
    
    ds.sort(key = lambda x : (-x.tongTien))
    
    for kh in ds:
        print(kh)