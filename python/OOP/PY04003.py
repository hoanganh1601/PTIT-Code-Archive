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
    
    def __str__(self):
        return f"{self.tu}/{self.mau}"

if __name__ == '__main__':
    tu, mau = map(int, input().split())
    print(PhanSo(tu, mau))