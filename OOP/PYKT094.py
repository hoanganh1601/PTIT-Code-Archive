import sys
input = sys.stdin.readline

class NhanVien:
    bangHeSo = {
        'A': [10, 12, 14, 20],
        'B': [10, 11, 13, 16],
        'C': [9, 10, 12, 14],
        'D': [8, 9, 11, 13]
    }
    
    def __init__(self, ma, ten, phongBan, luongCoBan, ngayCong):
        self.ma = ma
        self.ten = ten
        self.phongBan = phongBan
        self.luongCoBan = luongCoBan
        self.ngayCong = ngayCong
        self.luongChinh = self.tinhLuong()
        
    def getHeSo(self):
        loai = self.ma[0]
        nam = int(self.ma[1:3])
        cot = 0
        
        if nam <= 3:
            cot = 0
        elif nam  <= 8:
            cot = 1
        elif nam <= 15:
            cot = 2
        else:
            cot = 3
        
        return self.bangHeSo[loai][cot]
    
    def tinhLuong(self):
        return self.ngayCong * self.luongCoBan * self.getHeSo() * 1000
    
    def __str__(self):
        return f"{self.ma} {self.ten} {self.phongBan} {self.luongChinh}"
    
if __name__ == "__main__":
    n = int(input().strip())
    donVi = {}
    
    for _ in range(n):
        arr = input().strip().split()
        s = arr[0]
        t = " ".join(arr[1:])
        donVi[s] = t
    
    m = int(input().strip())
    # ds = []
    for _ in range(m):
        ma = input().strip()
        ten = input().strip()
        luongCoBan = int(input().strip())
        soCong = int(input().strip())
        
        nv = NhanVien(ma, ten, donVi[ma[3:]], luongCoBan, soCong)
        # ds.append(NhanVien(ma, ten, donVi[ma[3:]], luongCoBan, soCong))
        print(nv)