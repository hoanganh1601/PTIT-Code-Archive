import math

class PhanSo:
    def __init__(self, tu, mau):
        self.tu = tu
        self.mau = mau
        self.toiGian()
    
    def toiGian(self):
        tmp = math.gcd(self.tu, self.mau)
        self.tu //= tmp
        self.mau //= tmp
        
    def tong(self, other):
        tuMoi = self.tu * other.mau + self.mau * other.tu 
        mauMoi = self.mau * other.mau
        return PhanSo(tuMoi, mauMoi)
    
    def __str__(self):
        return f"{self.tu}/{self.mau}"

if __name__ == '__main__':
    x, y, z, t = map(int, input().split())
    p = PhanSo(x, y)
    q = PhanSo(z, t)
    print(p.tong(q))