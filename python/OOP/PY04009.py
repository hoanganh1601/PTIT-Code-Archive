import sys

class SoPhuc:
    def __init__(self, thuc, ao):
        self.thuc = thuc
        self.ao = ao

    def __add__(self, other):
        return SoPhuc(self.thuc + other.thuc, self.ao + other.ao)

    def __mul__(self, other):
        thuc = self.thuc * other.thuc - self.ao * other.ao
        ao = self.thuc * other.ao + self.ao * other.thuc
        return SoPhuc(thuc, ao)

    def __str__(self):
        if self.ao < 0:
            return f"{self.thuc} - {-self.ao}i"
        return f"{self.thuc} + {self.ao}i"


if __name__ == "__main__":
    data = iter(map(int, sys.stdin.read().split()))
    test = next(data)

    for _ in range(test):
        a = SoPhuc(next(data), next(data))
        b = SoPhuc(next(data), next(data))

        tong = a + b
        c = tong * a
        d = tong * tong

        print(c, d, sep=", ")