def rotate(s):
    total = 0

    for c in s:
        total += ord(c) - ord('A')

    res = ""
    for c in s:
        tmp = (ord(c) - ord('A') + total) % 26
        res += chr(tmp + ord('A'))

    return res


if __name__ == '__main__':
    test = int(input())

    for _ in range(test):
        s = input().strip()
        n = len(s) // 2

        # Divide
        s1 = s[:n]
        s2 = s[n:]

        # Rotate
        s1 = rotate(s1)
        s2 = rotate(s2)

        # Merge
        res = []
        for i in range(n):
            x = ord(s1[i]) - ord('A')
            y = ord(s2[i]) - ord('A')

            res.append(chr((x + y) % 26 + ord('A')))

        print("".join(res))