def cross_product(o, a, b):
    return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])

def solve(points):
    points = sorted(set(points))
    if len(points) <= 1:
        return points
    
    # Tim bao duoi
    lower = []
    for p in points:
        while(len(lower) >= 2 and cross_product(lower[-2], lower[-1], p) <= 0):
            lower.pop()
        lower.append(p)
        
    # Tim bao tren
    upper = []
    for p in reversed(points):
        while(len(upper) >= 2 and cross_product(upper[-2], upper[-1], p) <= 0):
            upper.pop()
        upper.append(p)

    # Gop hai bao
    return lower[:-1] + upper[:-1]

def get_area(points):
    k = len(points)
    if k < 3:
        return 0.0
    area = 0
    for i in range(k):
        j = (i + 1) % k
        area += points[i][0] * points[j][1]
        area -= points[j][0] * points[i][1]
    return abs(area) / 2.0

if __name__ == '__main__':
    test = int(input())
    for _ in range(test):
        n = int(input())
        points = []
        for _ in range(n):
            x, y = map(int, input().split())
            points.append((x, y))

        tmp = solve(points)
        print(f"{get_area(tmp):.3f}")