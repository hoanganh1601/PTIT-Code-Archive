import sys

if __name__ == '__main__':
    data = list(map(int, sys.stdin.read().split()))
    h, m, s = map(int, data[0:3])
    
    angle = ((h * 3600 + m * 60 + s) * 360) / (12 * 3600)
    print(f"Angle: {angle}")
    
    # h, m, s = map(int, input().split())
    
    # angle = (h % 12 + m / 60 + s / 3600) * 30
    # print(angle)
    
    # h,m,s: 3 15 00
    # Angle: 97.5