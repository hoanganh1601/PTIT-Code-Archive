import sys
from datetime import datetime

input = sys.stdin.readline

class KhachHang:
    def __init__(self, stt, ten, soPhong, ngayDen, ngayDi, phatSinh):
        self.stt = f"KH{stt:02d}"
        self.ten = ten
        self.soPhong = soPhong
        
        self.soNgay = (datetime.strptime(ngayDi, "%d/%m/%Y") - datetime.strptime(ngayDen, "%d/%m/%Y")).days + 1
        self.phatSinh = phatSinh
        self.tong = self.thanhTien()
    
    def thanhTien(self):
        donGia = [0, 25, 34, 50, 80]
        tang = int(self.soPhong[0])
        
        return self.soNgay * donGia[tang] + self.phatSinh

    def __str__(self):
        return f"{self.stt} {self.ten} {self.soPhong} {self.soNgay} {self.tong}"

if __name__ == '__main__':
    n = int(input().strip())
    ds = []
    for i in range(n):
        ten = input().strip()
        tang = input().strip()
        ngayDen = input().strip()
        ngayDi = input().strip()
        phatSinh = int(input().strip())
        
        ds.append(KhachHang(i + 1, ten, tang, ngayDen, ngayDi, phatSinh))
    
    ds.sort(key = lambda x : (-x.tong))
    
    for kh in ds:
        print(kh)