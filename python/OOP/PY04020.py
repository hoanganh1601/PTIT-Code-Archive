import sys
input = sys.stdin.readline

class MatHang:
    def __init__(self, ma, ten, soLuongMua, donGia, chietKhau):
        self.ma = ma
        self.ten = ten
        self.soLuongMua = soLuongMua
        self.donGia = donGia
        self.chietKhau = chietKhau
        
        self.tongTien = donGia * soLuongMua - chietKhau
        
    def __str__(self):
        return f"{self.ma} {self.ten} {self.soLuongMua} {self.donGia} {self.chietKhau} {self.tongTien}"

if __name__ == '__main__':
    n = int(input().strip())
    ds = []
    
    for _ in range(n):
        ma = input().strip()
        ten = input().strip()
        soLuongMua = int(input().strip())
        donGia = int(input().strip())
        chietKhau = int(input().strip())
        
        ds.append(MatHang(ma, ten, soLuongMua, donGia, chietKhau))
    
    ds.sort(key = lambda x : (-x.tongTien))
    for mh in ds:
        print(mh)