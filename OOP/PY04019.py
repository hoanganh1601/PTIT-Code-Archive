import sys
from decimal import Decimal, ROUND_HALF_UP

class ThiSinh:
    def __init__(self, stt, ten, lyThuyet, thucHanh):
        self.stt = f"TS0{stt}"
        self.ten = ten
        
        self.lyThuyet = self.chuanHoa(lyThuyet)
        self.thucHanh = self.chuanHoa(thucHanh)
        
        self.diemTong = self.lyThuyet + self.thucHanh
        self.trungBinh = (self.diemTong / 2).quantize(Decimal('0.01'), ROUND_HALF_UP)
        
        self.trangThai = self.getTrangThai()
        
    def chuanHoa(self, score):
        if score > 10:
            return Decimal(score / 10)
        return score
    
    def getTrangThai(self):
        tmp = self.trungBinh
        if tmp < Decimal('5'):
            return "TRUOT"
        elif tmp < Decimal('8'):
            return "CAN NHAC"
        elif tmp < Decimal('9.5'):
            return "DAT"
        else:
            return "XUAT SAC"
    
    def __str__(self):
        return f"{self.stt} {self.ten} {self.trungBinh:.2f} {self.trangThai}"

if __name__ == "__main__":
    n = int(input().strip())
    ds = []
    
    for i in range(n):
        ten = input().strip()
        lyThuyet = Decimal(input().strip())
        thucHanh = Decimal(input().strip())

        ds.append(ThiSinh(i + 1, ten, lyThuyet, thucHanh))

    ds.sort(key = lambda x : (-x.diemTong))
    for ts in ds:
        print(ts)
    
        