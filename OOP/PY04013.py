import sys
input = sys.stdin.readline

class TramMua:
    def __init__(self, stt, ten):
        self.stt = f"T{stt:02d}"
        self.ten = ten
        self.tongPhut = 0
        self.tongMua = 0
    
    def doiPhut(self, s):
        h, m = map(int, s.split(":"))
        return h * 60 + m
    
    def capNhat(self, batDau, ketThuc, luongMua):
        self.tongPhut += self.doiPhut(ketThuc) - self.doiPhut(batDau)
        self.tongMua += luongMua
    
    def luongMuaTrungBinh(self):
        return self.tongMua * 60 / self.tongPhut
    
    def __str__(self):
        return f"{self.stt} {self.ten} {self.luongMuaTrungBinh():.2f}"


if __name__ == '__main__':
    n = int(input())
    ds = {}
    for _ in range(n):
        ten = input().strip()
        batDau = input().strip()
        ketThuc = input().strip()
        luongMua = int(input())
        
        if ten not in ds:
            ds[ten] = TramMua(len(ds) + 1, ten)
        
        ds[ten].capNhat(batDau, ketThuc, luongMua)
    
    for tram in ds.values():
        print(tram)
            
        
    