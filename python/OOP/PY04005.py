import math
import sys

class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y
    def distance(self, other):
        dx = self.x - other.x
        dy = self.y - other.y
        return math.sqrt(dx * dx + dy * dy)

class Triangle:
    def __init__(self, a, b , c):
        self.a = a
        self.b = b
        self.c = c
    
    def isValid(self):
        return (self.b.x - self.a.x) * (self.c.y - self.a.y) != (self.c.x - self.a.x) * (self.b.y - self.a.y)
    
    def chuVi(self):
        return self.a.distance(self.b) + self.b.distance(self.c) + self.c.distance(self.a)
    
    def __str__(self):
        if not self.isValid():
            return "INVALID"

        return f"{self.chuVi():.3f}"

if __name__ == "__main__":
    test = int(input())
    data = iter(map(float, sys.stdin.read().split()))
    
    for _ in range(test):
        x1, y1, x2, y2, x3, y3 = next(data), next(data), next(data), next(data), next(data), next(data),
        
        a = Point(x1, y1)
        b = Point(x2, y2)
        c = Point(x3, y3)
        
        print(Triangle(a, b, c))