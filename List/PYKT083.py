import sys
input = sys.stdin.readline

if __name__ == '__main__':
    n = int(input())

    gia = {
        5: 10000,
        7: 15000,
        2: 20000,
        29: 50000,
        45: 70000
    }

    ds = {}

    for _ in range(n):
        bienSo, loaiXe, soGhe, huong, ngay = input().split()

        if huong == 'IN':
            ds[ngay] = ds.get(ngay, 0) + gia[int(soGhe)]

    for ngay, tien in ds.items():
        print(f"{ngay}: {tien}")