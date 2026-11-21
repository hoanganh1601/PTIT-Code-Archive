def find_char(n, k):
    mid = 2 ** (n - 1)
    if k == mid:
        return chr(ord('A') + n - 1)
    elif k < mid:
        return find_char(n - 1, k)
    
    return find_char(n - 1, k - mid)

if __name__ == '__main__':
    test = int(input())
    for _ in range(test):
        n, k = map(int, input().split())
        print(find_char(n, k))