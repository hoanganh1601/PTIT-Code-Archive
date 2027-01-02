import sys
from datetime import datetime
input = sys.stdin.readline
# data = iter(map(int, sys.stdin.read().split()))

class Phim:
    def __init__(self, stt, theLoai, khoiChieu, ten, soTapPhim):
        self.stt = f"P{stt:03d}"
        self.theLoai = theLoai
        self.khoiChieu = datetime.strptime(khoiChieu, '%d/%m/%Y')
        self.ten = ten
        self.soTapPhim = soTapPhim
    
    def __str__(self):
        return f"{self.stt} {self.theLoai} {self.khoiChieu:%d/%m/%Y} {self.ten} {self.soTapPhim}"
    
if __name__ == '__main__':
    n, m = map(int, input().strip().split())
    theLoai = {}
    ds = []
    
    for i in range(1, n + 1):
        ma = f"TL{i:03d}"
        theLoai[ma] = input().strip()
    
    for i in range(m):
        ma = input().strip()
        khoiChieu = input().strip()
        ten = input().strip()
        soTap = int(input().strip())
        
        tl = theLoai[ma]
        ds.append(Phim(i + 1, tl, khoiChieu, ten, soTap))
    
    ds.sort(key = lambda x : (x.khoiChieu, x.ten, -x.soTapPhim))
    
    for p in ds:
        print(p)