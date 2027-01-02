import sys

if __name__ == '__main__':
    data = list(map(int, sys.stdin.read().split()))

    start = data[0] * 3600 + data[1] * 60 + data[2]
    end = data[3] * 3600 + data[4] * 60 + data[5]
    
    print((end - start) % 86400)
    
