import sys
input = sys.stdin.readline

if __name__ == '__main__':
    n = int(input())
    ds = {}
    chuDe = ""

    for _ in range(n):
        s = input().strip()

        if s == "":
            chuDe = ""
        elif chuDe == "":
            chuDe = s
            ds[chuDe] = ds.get(chuDe, 0)
        else:
            ds[chuDe] += 1

    for key, value in ds.items():
        print(f"{key}: {value}")