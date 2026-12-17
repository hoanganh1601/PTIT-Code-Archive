import sys
input = sys.stdin.readline

class SinhVien:
    def __init__(self, msv, ten, lop):
        self.msv = msv
        self.ten = ten
        self.lop = lop
        self.diem = 10
    
    def tinhDiem(self, s):
        self.diem = max(0, 10 - 2 * s.count('v') - s.count('m'))

    def __str__(self):
        res = f"{self.msv} {self.ten} {self.lop} {self.diem}"
        if self.diem == 0:
            res += " KDDK"
        return res

if __name__ == '__main__':
    ds = {}
    n = int(input())
    for _ in range(n):
        msv = input().strip()
        ten = input().strip()
        lop = input().strip()
        
        sv = SinhVien(msv, ten, lop)
        ds[msv] = sv
    
    for _ in range(n):
        ma, s = input().strip().split()
        ds[ma].tinhDiem(s)
        
    for sv in ds.values():
        print(sv)