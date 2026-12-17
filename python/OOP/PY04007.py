import sys
import math

class Matrix:
    def __init__(self, n, m, a):
        self.n = n
        self.m = m
        self.a = a
    def chuyenVi(self):
        res = [[0] * self.n for _ in range(self.m)]
        
        for i in range(self.n):
            for j in range(self.m):
                res[j][i] = self.a[i][j]
        
        return Matrix(self.m, self.n, res)

    def mul(self, other):
        res = [[0] * other.m for _ in range(self.n)]
        
        for i in range(self.n):
            for j in range(self.m):
                for k in range(other.m):
                    res[i][k] += self.a[i][j] * other.a[j][k]
        
        return Matrix(self.n, other.m, res) 

if __name__ == '__main__':
    test = int(input())
    data = iter(map(int, sys.stdin.read().split()))
    for _ in range(test):
        n, m = next(data), next(data)
        arr = [[next(data) for _ in range(m)] for _ in range(n)]
        
        A = Matrix(n, m, arr)
        B = A.chuyenVi()
        
        C = A.mul(B)
        
        for i in range(C.n):
            print(*C.a[i])