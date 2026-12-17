import sys
from decimal import Decimal, ROUND_HALF_UP

class TayDua:
    def __init__(self, ten, donVi, denDich):
        self.ten = ten
        self.donVi = donVi
        self.ma = self.taoMa()
        
        self.soPhut = Decimal(self.doiPhut(denDich) - self.doiPhut("6:00"))
        self.tocDo = self.tinhTocDo()

    def doiPhut(self, s):
        h, m = map(int, s.split(":"))
        return h * 60 + m

    def taoMa(self):
        a = self.ten.split()
        b = self.donVi.split()
        
        res = ''
        for x in b:
            res += x[0].upper()
        for x in a:
            res += x[0].upper()
        
        return res

    def tinhTocDo(self):
        return ((120 * 60) / self.soPhut).quantize(Decimal('1'), ROUND_HALF_UP)
    
    def __str__(self):
        return f"{self.ma} {self.ten} {self.donVi} {self.tocDo} Km/h"

if __name__ == '__main__':
    n = int(input().strip())
    ds = []
    
    for _ in range(n):
        ten = input().strip()
        donVi = input().strip()
        denDich = input().strip()
        
        ds.append(TayDua(ten, donVi, denDich))
    
    ds.sort(key = lambda x : (x.soPhut))
    for tayDua in ds:
        print(tayDua)
    