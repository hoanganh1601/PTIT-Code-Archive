from collections import Counter
from struct import unpack_from

def doc_file(ten_file):
    with open(ten_file, 'rb') as f:
        data = f.read()

    pos = data.find(b'java.lang.Number')
    if pos == -1:
        return Counter()

    i = data.index(b'\x78\x70', pos) + 2
    x = unpack_from('>I', data, i)[0]
    i += 4

    dem = Counter([x])
    da_doc = [x]

    while data[i] != 0x78:
        if data[i] == 0x73:
            x = unpack_from('>I', data, i + 6)[0]
            da_doc.append(x)
            i += 10
        else:
            ma = unpack_from('>I', data, i + 1)[0]
            x = da_doc[ma - 0x7E0004]
            i += 5

        dem[x] += 1

    return dem


def check(n):
    s = str(n)

    if len(s) < 2:
        return False

    for i in range(1, len(s)):
        if s[i] < s[i - 1]:
            return False

    return True


if __name__ == '__main__':
    a = doc_file('DATA1.in')
    b = doc_file('DATA2.in')

    for x in sorted(a.keys() & b.keys()):
        if check(x):
            print(x, a[x], b[x])