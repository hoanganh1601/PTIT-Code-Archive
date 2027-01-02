import sys
from decimal import Decimal, ROUND_HALF_UP
input = sys.stdin.readline

class ThiSinh:
    def __init__(self, stt, ten, mon1, mon2, mon3):
        self.stt = f"SV{stt:02d}"
        self.ten = self.chuanHoa(ten)
        self.diemTB = (Decimal(mon1 * 3 + mon2 * 3 + mon3 * 2) / 8).quantize(Decimal("0.01"), ROUND_HALF_UP)
        
        self.rank = 0
    
    def chuanHoa(self, ten):
        return " ".join(ten.strip().split()).title()
    
    def __str__(self):
        return f"{self.stt} {self.ten} {self.diemTB:.2f} {self.rank}"

if __name__ == '__main__':
    n = int(input().strip())
    ds = [] 
    
    for i in range(n):
        ten = input().strip()
        mon1 = int(input().strip())
        mon2 = int(input().strip())
        mon3 = int(input().strip())
        
        ds.append(ThiSinh(i + 1, ten, mon1, mon2, mon3))
    
    ds.sort(key = lambda x : (-x.diemTB, x.stt))
    
    for i in range(n):
        if i > 0 and ds[i].diemTB == ds[i - 1].diemTB:
            ds[i].rank = ds[i - 1].rank
        else:
            ds[i].rank = i + 1

        print(ds[i])
        
    # for ts in ds:
    #     print(ts) 