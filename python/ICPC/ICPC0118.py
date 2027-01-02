if __name__ == '__main__':
    cung = [
        "Ma Ket", "Bao Binh", "Song Ngu", "Bach Duong",
        "Kim Nguu", "Song Tu", "Cu Giai", "Su Tu",
        "Xu Nu", "Thien Binh", "Thien Yet", "Nhan Ma",
        "Ma Ket"
    ]

    ngay = [0, 20, 19, 21, 20, 21, 21, 23, 23, 23, 23, 23, 22]

    test = int(input())

    for _ in range(test):
        d, m = map(int, input().split())

        if d >= ngay[m]:
            print(cung[m])
        else:
            print(cung[m - 1])