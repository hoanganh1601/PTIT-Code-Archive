if __name__ == '__main__':
    test = int(input())

    for _ in range(test):
        s = input().strip()

        print("YES" if s[0] == s[-1] else "NO")