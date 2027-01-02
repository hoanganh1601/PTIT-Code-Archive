from math import hypot, pi

a, b = sorted(map(int, input().split()))
c = hypot(a, b)

r = a * b / (a + b + c)
d = hypot(b - r, r)
q = (d - r) / (d + r)

s_circle = pi * r * r / (1 - q * q)
s_triangle = a * b / 2

print(f"{s_circle / s_triangle:.4f}")