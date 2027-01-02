import sys


def main():
    data = sys.stdin.buffer.read().split()
    if not data:
        return

    n = int(data[0])
    q = int(data[1])

    diff = bytearray(n + 2)
    idx = 2
    for _ in range(q):
        x = int(data[idx])
        y = int(data[idx + 1])
        idx += 2
        if x > y:
            x, y = y, x
        diff[x] ^= 1
        diff[y + 1] ^= 1

    res = []
    cur = 0
    for i in range(1, n + 1):
        cur ^= diff[i]
        res.append("1" if cur else "0")

    sys.stdout.write(" ".join(res) + "\n")


if __name__ == "__main__":
    main()