import sys
from decimal import Decimal

class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y


class Triangle:
    def __init__(self, a, b, c):
        self.a = a
        self.b = b
        self.c = c

    def cross(self):
        abx = self.b.x - self.a.x
        aby = self.b.y - self.a.y
        acx = self.c.x - self.a.x
        acy = self.c.y - self.a.y

        return abx * acy - aby * acx

    def isValid(self):
        return self.cross() != 0

    def dienTich(self):
        return abs(self.cross()) / 2

    def __str__(self):
        if not self.isValid():
            return "INVALID"

        return f"{self.dienTich():.2f}"


if __name__ == "__main__":
    test = int(input())
    data = map(Decimal, sys.stdin.read().split())

    for _ in range(test):
        a = Point(next(data), next(data))
        b = Point(next(data), next(data))
        c = Point(next(data), next(data))

        print(Triangle(a, b, c))