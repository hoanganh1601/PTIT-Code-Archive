import sys
import re

input = sys.stdin.buffer.readline
high = re.compile(rb' (?:99[0-9]{6}|[01][0-9]{8,})').findall

def solve(s):
    val1 = val2 = val3 = -10**9
    start = 0
    find = bytes.split

    if b'\t' in s or b'+' in s:
        s = s.translate(bytes.maketrans(b'\t+', b'  '))

    while start < len(s):
        end = s.find(b' ', start + 65536)
        if end == -1:
            end = len(s)

        for x in map(int, find(s[start:end])):
            if x <= val3:
                continue

            if x > val1:
                val1, val2, val3 = x, val1, val2
            elif x > val2:
                val2, val3 = x, val2
            else:
                val3 = x

        if val3 == 10**8:
            break

        if val3 >= 99000000:
            find = high
        elif find is bytes.split and str(val3).startswith('9'):
            d = len(str(val3))
            pattern = rb' (?:9[0-9]{%d,}|[0-9]{%d,})' % (d-1, d+1)
            find = re.compile(pattern).findall

        start = end

    return val1 + val2 + val3

if __name__ == '__main__':
    for _ in range(int(input())):
        n = int(input())
        print(solve(input()))