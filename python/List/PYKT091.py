if __name__ == '__main__':
    ds = {}
    maxLen = 0

    with open('VANBAN.in', 'r') as f:
        for s in f.read().split():
            if s == s[::-1]:
                ds[s] = ds.get(s, 0) + 1
                maxLen = max(maxLen, len(s))

    for key, value in ds.items():
        if len(key) == maxLen:
            print(key, value)