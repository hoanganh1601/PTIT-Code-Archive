import sys
from decimal import Decimal, ROUND_HALF_UP
input = sys.stdin.readline

class GiaoVien:
    def __init__(self, stt, ten, maXetTuyen, diemTin, diemChuyen):
        self.stt = f"GV{stt:02d}"
        self.ten = ten

        ds = {'A': "TOAN", 'B': "LY", 'C': 'HOA'}
        a = [-1, Decimal('2.0'), Decimal('1.5'), Decimal('1.0'), Decimal('0.0')]
        self.diemUuTien = a[int(maXetTuyen[1])]
        self.monHoc = ds[maXetTuyen[0]]
        
        self.diemTin = diemTin
        self.diemChuyen = diemChuyen
        self.tongDiem = self.tinhDiem()

        
        if self.tongDiem >= Decimal('18'):
            self.trangThai = 'TRUNG TUYEN'
        else:
            self.trangThai = 'LOAI'

    def tinhDiem(self):
        return (self.diemTin * 2 + self.diemChuyen + self.diemUuTien).quantize(Decimal('0.1'), ROUND_HALF_UP)
    
    def __str__(self):
        return f"{self.stt} {self.ten} {self.monHoc} {self.tongDiem:.1f} {self.trangThai}"

if __name__ == '__main__':
    n = int(input().strip())
    ds = []
    for i in range(n):
        ten = input().strip()
        maXetTuyen = input().strip()
        diemTin = Decimal(input().strip())
        diemChuyenMon = Decimal(input().strip())
        
        ds.append(GiaoVien(i + 1, ten, maXetTuyen, diemTin, diemChuyenMon))
    
    ds.sort(key = lambda x : (-x.tongDiem))
    for gv in ds:
        print(gv)