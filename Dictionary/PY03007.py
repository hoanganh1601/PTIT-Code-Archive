import sys
import re

if __name__ == '__main__':
    s = sys.stdin.read()

    arr = re.split(r'[.?!]+', s)

    for x in arr:
        x = ' '.join(x.split())

        if any(c.isalnum() for c in x):
            print(x.capitalize())