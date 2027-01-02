if __name__ == '__main__':
    n = int(input())
    ds = set()

    for _ in range(n):
        s = input()
        ds.add(s)

    print(len(ds))