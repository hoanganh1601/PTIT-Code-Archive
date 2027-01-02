# import sys
from datetime import datetime
# input = sys.stdin.readline

class CaThi:
    def __init__(self, stt, ngayThi, gioThi, phongThi):
        self.stt = f"C{stt:03d}"
        self.thoiGian = datetime.strptime(ngayThi + " " + gioThi, "%d/%m/%Y %H:%M")
        self.phongThi = phongThi
        
    def __str__(self):
        return f"{self.stt} {self.thoiGian:%d/%m/%Y %H:%M} {self.phongThi}"

if __name__ == '__main__':
    
    with open("CATHI.in", 'r') as f:
        input = f.readline
    
        test = int(input().strip())
        ds = []
        
        for i in range(test):
            ngayThi = input().strip()
            gioThi = input().strip()
            phongThi = input().strip()
            
            ds.append(CaThi(i + 1, ngayThi, gioThi, phongThi))
        
        ds.sort(key = lambda x : (x.thoiGian, x.stt))
        for ct in ds:
            print(ct)