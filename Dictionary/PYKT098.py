def check(s):
    tmp = s[1:] if s[0] in '+-' else s

    if not tmp.isascii() or not tmp.isdigit():
        return False

    tmp = tmp.lstrip('0')

    if len(tmp) != 10:
        return len(tmp) < 10

    limit = '2147483648' if s[0] == '-' else '2147483647'

    return tmp <= limit

if __name__ == '__main__':
    ds = []

    with open('DATA.in', 'r') as f:
        for line in f:
            for x in line.split():
                if not check(x):
                    ds.append(x)

    ds.sort()

    print(' '.join(ds))