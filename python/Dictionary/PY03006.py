import sys
import re
input = sys.stdin.readline

if __name__ == '__main__':
    n = int(input())
    ds = {}

    for _ in range(n):
        s = input().lower()
        s = re.sub(r'[0-9]', '', s)

        for word in re.findall(r'[a-z]+', s):
            ds[word] = ds.get(word, 0) + 1

    a = sorted(ds.items(), key=lambda x: (-x[1], x[0]))

    for word, cnt in a:
        print(word, cnt)