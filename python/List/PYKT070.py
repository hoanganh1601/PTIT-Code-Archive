from datetime import datetime

class MonThi:
    def __init__(self, ma, ten, hinhThuc):
        self.ma = ma
        self.ten = ten
        self.hinhThuc = hinhThuc

class CaThi:
    def __init__(self, stt, ngayThi, gioThi, soPhong):
        self.stt = f"C{stt:03d}"
        self.thoiGian = datetime.strptime(ngayThi + " " + gioThi, "%d/%m/%Y %H:%M")
        self.soPhong = soPhong
    
class LichThi:
    def __init__(self, caThi, monThi, nhom, soSV):
        self.caThi = caThi
        self.monThi = monThi
        self.nhom = nhom
        self.soSV = soSV
    
    def __str__(self):
        return f"{self.caThi.thoiGian:%d/%m/%Y %H:%M} {self.caThi.soPhong} {self.monThi.ten} {self.nhom} {self.soSV}"

if __name__ == '__main__':
    dsMon = {}
    dsCa = {}
    ds = []
    
    with open("MONTHI.in", 'r') as f:
        input = f.readline
        n = int(input().strip())
        
        for _ in range(n):
            ma = input().strip()
            ten = input().strip()
            hinhThuc = input().strip()
            
            dsMon[ma] = MonThi(ma, ten, hinhThuc)
    
    with open("CATHI.in", 'r') as f:
        input = f.readline
        n = int(input().strip())
        
        for i in range(n):
            ngayThi = input().strip()
            gioThi = input().strip()
            phongThi = input().strip()
            
            ca = CaThi(i + 1, ngayThi, gioThi, phongThi)
            dsCa[ca.stt] = ca
        

    with open("LICHTHI.in", 'r') as f:
        input = f.readline
        n = int(input().strip())
        
        for i in range(n):
            maCa, monThi, nhom, soSV = input().strip().split()
            ds.append(LichThi(dsCa[maCa], dsMon[monThi], nhom, soSV))
    
    ds.sort(key = lambda x : (x.caThi.thoiGian, x.caThi.stt))
    for lt in ds:
        print(lt)