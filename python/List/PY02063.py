if __name__ == '__main__':
    n = int(input())
    a = list(map(int, input().split()))

    a.sort()

    val1 = a[-1] * a[-2]
    val2 = a[0] * a[1]
    val3 = a[-1] * a[-2] * a[-3]
    val4 = a[0] * a[1] * a[-1]

    print(max(val1, val2, val3, val4))