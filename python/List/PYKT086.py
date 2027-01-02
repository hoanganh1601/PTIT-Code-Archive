if __name__ == '__main__':
    with open('DATA.in', 'r') as f:
        input = f.readline

        test = int(input())

        for _ in range(test):
            b = int(input())
            s = input().strip()

            n = int(s, 2)

            if b == 2:
                print(bin(n)[2:])
            elif b == 4:
                if len(s) % 2 != 0:
                    s = '0' + s

                res = ""
                for i in range(0, len(s), 2):
                    res += str(int(s[i:i + 2], 2))

                print(res.lstrip('0') or '0')
            elif b == 8:
                print(oct(n)[2:])
            else:
                print(hex(n)[2:].upper())