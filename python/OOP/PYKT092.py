import sys
from decimal import Decimal, ROUND_HALF_UP

input = sys.stdin.readline

class ThiSinh:
    def __init__(self, stt, ten, diemThi, danToc, khuVuc):
        self.stt = f"TS{stt:02d}"
        self.ten = self.chuanHoa(ten)
        
        ds = [0, Decimal('1.5'), Decimal('1'), Decimal('0')]
        self.uuTienKV = ds[khuVuc]
        
        if danToc != 'Kinh':
            self.uuTienDT = Decimal('1.5')
        else:
            self.uuTienDT = Decimal('0')

        self.tongDiem = (diemThi + self.uuTienDT + self.uuTienKV).quantize(Decimal('0.1'), ROUND_HALF_UP)
        
        if self.tongDiem >= Decimal('20.5'):
            self.trangThai = "Do"
        else:
            self.trangThai = "Truot"
        
    def chuanHoa(self, ten):
        a = ten.strip().split()
        res = ""
        for x in a:
            res += x.title()
            res += " "
        return res.strip()
    
    def __str__(self):
        return f"{self.stt} {self.ten} {self.tongDiem:.1f} {self.trangThai}"


if __name__ == '__main__':
    n = int(input().strip())
    ds = []
    
    for i in range(n):
        ten = input().strip()
        diemThi = Decimal(input().strip())
        danToc = input().strip()
        khuVuc = int(input().strip())
        
        ds.append(ThiSinh(i + 1, ten, diemThi, danToc, khuVuc))
    
    ds.sort(key = lambda x : (-x.tongDiem, x.stt))
    
    for ts in ds:
        print(ts)