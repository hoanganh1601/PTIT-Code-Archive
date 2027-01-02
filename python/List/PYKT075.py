class DanhBa:
    def __init__(self, hoTen, sdt, ngay):
        self.hoTen = hoTen
        self.sdt = sdt
        self.ngay = ngay

        arr = hoTen.split()
        self.ten = arr[-1]
        self.hoDem = " ".join(arr[:-1])

    def __str__(self):
        return f"{self.hoTen}: {self.sdt} {self.ngay}"


if __name__ == '__main__':
    ds = []
    ngay = ""

    with open("SOTAY.txt", "r", encoding="utf-8") as f:
        for line in f:
            s = line.strip()

            if not s:
                continue

            if s.startswith("Ngay "):
                ngay = s.split()[1]
            else:
                hoTen = s
                sdt = f.readline().strip()

                ds.append(DanhBa(hoTen, sdt, ngay))

    ds.sort(key=lambda x: (x.ten, x.hoDem))

    with open("DIENTHOAI.txt", "w", encoding="utf-8") as f:
        for x in ds:
            print(x, file=f)