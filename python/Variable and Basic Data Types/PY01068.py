def Try(i):
    if len(res) == k:
        print(" ".join(res))
        return

    for j in range(i, len(arr) - k + len(res) + 1):
        res.append(arr[j])
        Try(j + 1)
        res.pop()

if __name__ == '__main__':
    n, k = map(int, input().split())
    arr = sorted(set(input().split()))
    res = []
    Try(0)
    