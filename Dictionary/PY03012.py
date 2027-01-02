import sys
input = sys.stdin.readline

class SinhVien:
    def __init__(self, ten, dung, submit):
        self.ten = ten
        self.dung = dung
        self.submit = submit

    def __str__(self):
        return f"{self.ten} {self.dung} {self.submit}"

if __name__ == '__main__':
    n = int(input())
    ds = []

    for _ in range(n):
        ten = input().strip()
        dung, submit = map(int, input().split())

        ds.append(SinhVien(ten, dung, submit))

    ds.sort(key=lambda x: (-x.dung, x.submit, x.ten))

    for sv in ds:
        print(sv)