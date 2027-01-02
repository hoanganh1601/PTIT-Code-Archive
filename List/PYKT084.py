import sys
input = sys.stdin.readline

if __name__ == '__main__':
    n = int(input())

    chuDe = ""
    cnt = 0

    for _ in range(n):
        s = input().strip()

        if s == "":
            if chuDe != "":
                print(f"{chuDe}: {cnt}")
            chuDe = ""
            cnt = 0
        elif chuDe == "":
            chuDe = s
        else:
            cnt += 1

    if chuDe != "":
        print(f"{chuDe}: {cnt}")